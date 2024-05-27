import os

from alamake.svc import svc
from alamake.target_base import TargetBase


# --------------------
class TargetGtest(TargetBase):
    # --------------------
    @classmethod
    def create(cls, targets, target_name):
        impl = TargetGtest(target_name)
        targets.append(impl)
        return impl

    # --------------------
    def __init__(self, target_name):
        super().__init__(target_name)

        # c++   -fdiagnostics-color=always -g -fprofile-arcs -ftest-coverage -DGTEST_HAS_PTHREAD=1 -std=gnu++20
        # -MD -MT ut/ut_test1.cpp.o -MF xx/ut_test1.cpp.o.d -o ut/ut_test1.cpp.o -c ./ut/ut_test1.cpp

        self._objs = ''
        self._cxx = 'g++'
        self._cpp_flags = '-g -fdiagnostics-color=always -fprofile-arcs -ftest-coverage -DGTEST_HAS_PTHREAD=1 -std=gnu++20'
        # c++ -g debug/ut/ut_test1.cpp.o -o ut  /usr/lib/x86_64-linux-gnu/libgtest.a -lpthread -lgcov
        self._ld_flags = '/usr/lib/x86_64-linux-gnu/libgtest.a -lpthread -lgcov'

        self._includes = [
            'src'
        ]
        self._inc_dirs = ''
        for incdir in self._includes:
            self._inc_dirs += f' "-I{incdir}" '

    # --------------------
    @property
    def target_type(self):
        return 'gtest'

    # --------------------
    def gen_target(self):
        svc.log.highlight(f'gen target {self.target}, type:{self.target_type}')

        self._gen_args()
        self._gen_init()
        self._gen_app()
        self._gen_link()

    # --------------------
    def _gen_args(self):
        # create output build directory
        os.makedirs(self.build_dir, exist_ok=True)
        self._writeln('')

    # --------------------
    def _gen_init(self):
        rule = f'{self.target}-init'
        self.add_rule(rule)

        self._writeln(f'## {self.target}: initialize for debug build')
        self._writeln(f'{rule}:')
        self._writeln('\tmkdir -p debug')
        self._writeln('')

    # --------------------
    def _gen_app(self):
        rule = f'{self.target}-build'
        self.add_rule(rule)

        build_deps = ''
        for file in self.source:
            obj = f'{self.build_dir}/{file}.o'
            dst_dir = os.path.dirname(obj)
            if not os.path.isdir(dst_dir):
                os.makedirs(dst_dir, exist_ok=True)
            # TODO can this be moved to makefile in init: target?

            # gen clean paths
            clean_path = dst_dir.replace(f'{self.build_dir}/', '')
            self.add_clean(f'{clean_path}/*.o')
            self.add_clean(f'{clean_path}/*.d')

            self._writeln(f'{obj}: {file}')
            self._writeln(f'\t{self._cxx} -c {self._cpp_flags} {self._inc_dirs} {file} -o {obj}')
            self._objs += f'{obj} '
            build_deps += f'{file} '

        self._writeln('')
        self._writeln(f'## {self.target}: build source files')
        self._writeln(f'{rule}: {self._objs}')
        self._writeln('')

    # --------------------
    def _gen_link(self):
        rule = f'{self.target}-link'
        self.add_rule(rule)

        exe = f'{self.build_dir}/{self.target}'
        self._writeln(f'{exe}: {self._objs}')
        self._writeln(f'\t{self._cxx} {self._objs} {self._ld_flags} -o {exe}')
        self._writeln('')
        self.add_clean(self.target)

        self._writeln(f'## {self.target}: link')
        self._writeln(f'{rule}: {exe} {self.target}-build')
