import glob
import os

from pyalamake.lib.svc import svc
from pyalamake.lib.target_base import TargetBase


# --------------------
class TargetArduinoCore(TargetBase):
    # --------------------
    def __init__(self, target_name):
        super().__init__(target_name)

        self._shared_info = None

        self._coredir = 'arduino_core'
        self._libdir = None
        self._objs = []
        self._inc_dirs = []

    # --------------------
    @property
    def target_type(self):
        return 'arduino_core'

    # --------------------
    @property
    def shared_info(self):
        return self._shared_info

    # --------------------
    def set_shared_info(self, shared_info):
        self._shared_info = shared_info

    # --------------------
    def check(self):
        # TODO add checks
        pass

    # --------------------
    def gen_target(self):
        svc.log.highlight(f'gen target {self.target}, type:{self.target_type}')

        self._libdir = f'{self.shared_info.arduino_dir}/hardware/arduino/avr/cores/arduino'

        self.shared_info.corelib = f'{self.build_dir}/{self.shared_info.corelib_name}'
        self.add_clean(self.shared_info.corelib_name)
        self._inc_dirs = ''
        for incdir in self.shared_info.core_includes:
            self._inc_dirs += f' "-I{incdir}" '

        self._gen_core()

    # --------------------
    def _gen_core(self):
        # create dst core dir
        core_dir = f'{self.build_dir}/{self._coredir}'
        if not os.path.isdir(core_dir):
            os.makedirs(core_dir, exist_ok=True)

        self._gen_core_compile()
        self._gen_core_link()
        self._writeln('')

    # --------------------
    def _gen_core_compile(self):
        rule = f'{self.target}-compile'
        self.add_rule(rule)

        cpp_files = self._gen_core_cpp_compile()
        c_files = self._gen_core_c_compile()

        # add clean rules
        self.add_clean(f'{self._coredir}/*.o')
        self.add_clean(f'{self._coredir}/*.d')

        src_deps = ''
        for (src, _) in cpp_files + c_files:
            src_deps += f' {src}'

        self._writeln(f'## {self.target}: compile arduino core source files')
        self._writeln(f'{rule}: {src_deps}')
        self._writeln('')

    # --------------------
    def _gen_core_cpp_compile(self):
        src_files = []
        for src in glob.glob(f'{self._libdir}/*.cpp', recursive=True):
            obj = src.replace(self._libdir, f'{self.build_dir}/{self._coredir}') + '.o'
            src_files.append((src, obj))

        for src, obj in src_files:
            # TODO how to do these without conflict across targets?
            self._writeln(f'{obj}: {src}')
            self._writeln(f'\t{self.shared_info.cpp} {self.shared_info.cpp_flags} {self._inc_dirs} {src} -o {obj}')
            self._objs.append(obj)

        self._writeln('')

        return src_files

    # --------------------
    def _gen_core_c_compile(self):
        src_files = []
        for src in glob.glob(f'{self._libdir}/*.c', recursive=True):
            obj = src.replace(self._libdir, f'{self.build_dir}/{self._coredir}') + '.o'
            src_files.append((src, obj))

        for src, obj in src_files:
            # TODO how to do these without conflict across targets
            self._writeln(f'{obj}: {src}')
            self._writeln(f'\t{self.shared_info.cc} {self.shared_info.cc_flags} {self._inc_dirs} {src} -o {obj}')
            self._objs.append(obj)

        self._writeln('')

        return src_files

    # --------------------
    def _gen_core_link(self):
        rule = f'{self.target}-link'
        self.add_rule(rule)

        self._writeln(f'## {self.target}: create arduino core library')
        self._writeln(f'{rule}: {self.shared_info.corelib}')
        self._writeln('')

        obj_deps = ' '.join(self._objs)
        self._writeln(f'{self.shared_info.corelib}: {obj_deps}')
        self._writeln(f'\trm -f {self.build_dir}/{self.shared_info.corelib_name}')
        for obj in self._objs:
            self._writeln(f'\t{self.shared_info.ar} rcs {self.shared_info.corelib} {obj}')
