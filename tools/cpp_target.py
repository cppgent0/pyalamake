import os

from .target_base import TargetBase


# --------------------
class CppTarget(TargetBase):
    # --------------------
    def __init__(self, target_name):
        super().__init__(target_name)

        self._objs = ''

    # --------------------
    @property
    def target_type(self):
        return 'cpp'

    # --------------------
    def gen_target(self):
        self._gen_args()
        self._gen_init()
        self._gen_app()
        self._gen_link()

    # --------------------
    def _gen_args(self):
        # compile flags
        self._writeln('CPP = g++')
        # self._writeln('GENERAL_FLAGS = -c -g -Wall -ffunction-sections -fdata-sections')
        # TODO move std c++ to base
        self._writeln('CPP_FLAGS = -std=c++20')
        # TODO handle LD_FLAGS

        # include directories
        # TODO move to base
        self._writeln('INCLUDE_FILES = '
                      '"-Isrc" '
                      )
        # library sources
        self._writeln('')

        # output build directory
        os.makedirs(self.build_dir, exist_ok=True)
        self._writeln(f'BUILD_DIR={self.build_dir}')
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
            obj = f'$(BUILD_DIR)/{file}.o'
            objpath = obj.replace('$(BUILD_DIR)', self.build_dir)
            dst_dir = os.path.dirname(objpath)
            if not os.path.isdir(dst_dir):
                os.makedirs(dst_dir, exist_ok=True)
            # TODO can this be moved to makefile in init: target?

            self._writeln(f'{obj}: {file}')
            self._writeln(f'\t$(CPP) -c $(CPP_FLAGS) $(INCLUDE_FILES) {file} -o {obj}')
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

        exe = f'$(BUILD_DIR)/{self.target}'
        self._writeln(f'{exe}: {self._objs}')
        self._writeln(f'\t$(CPP) $(CPP_FLAGS) $(LD_FLAGS) {self._objs} -o {exe}')

        self._writeln(f'## {self.target}: link')
        self._writeln(f'{rule}: {exe} {self.target}-build')
