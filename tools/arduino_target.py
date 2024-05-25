import glob
import os

from .target_base import TargetBase


# --------------------
class ArduinoTarget(TargetBase):
    # --------------------
    def __init__(self, target_name):
        super().__init__(target_name)

        self._avrdude_port = 'unset'
        self._avrdude_baudrate = 0

        # where you installed Arduino
        self._arduino_dir = '/usr/share/arduino'
        self._cc = 'avr-gcc'
        self._cpp = 'avr-g++'
        self._ar = 'avr-ar'
        self._obj_copy = 'avr-objcopy'
        self._f_cpu = '16000000'
        self._mcu = 'atmega328p'
        self._common_flags = f'-c -g -Os -Wall -ffunction-sections -fdata-sections ' \
                             f'-mmcu={self._mcu} -DF_CPU={self._f_cpu}L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106'
        self._cpp_flags = f'{self._common_flags} -fno-exceptions -std=c++11'
        self._cc_flags = self._common_flags

        self._includes = [
            'src',
            f'{self._arduino_dir}/hardware/arduino/avr/cores/arduino',
            f'{self._arduino_dir}/hardware/arduino/avr/variants/standard',
        ]
        self._inc_dirs = ''
        for incdir in self._includes:
            self._inc_dirs += f' "-I{incdir}" '

        self._libdir = f'{self._arduino_dir}/hardware/arduino/avr/cores/arduino'

        self._avrdude_dir = '/usr/share/arduino/hardware/tools'
        self._avrdude = 'avrdude'

        # info for core
        self._coredir = 'arduino_core'
        self._corelib_name = 'arduino_core.a'
        self._corelib = None

        # these need to be set below
        self._elffile = None
        self._eepfile = None
        self._hexfile = None
        self._app_deps = None
        self._objs = []

    # --------------------
    @property
    def target_type(self):
        return 'arduino'

    # --------------------
    @property
    def avrdude_port(self):
        return self._avrdude_port

    # --------------------
    def set_avrdude_port(self, val):
        self._avrdude_port = val

    # --------------------
    @property
    def avrdude_baudrate(self):
        return self._avrdude_baudrate

    # --------------------
    def set_avrdude_baudrate(self, val):
        self._avrdude_baudrate = val

    # --------------------
    def gen_target(self):
        self._corelib = f'{self.build_dir}/{self._corelib_name}'
        self.add_clean(self._corelib_name)

        self._elffile = f'{self.build_dir}/{self.target}.elf'
        self.add_clean(f'{self.target}.elf')

        self._eepfile = f'{self.build_dir}/{self.target}.eep'
        self.add_clean(f'{self.target}.eep')

        self._hexfile = f'{self.build_dir}/{self.target}.hex'
        self.add_clean(f'{self.target}.hex')

        self._gen_args()
        self._gen_init()
        self._gen_core()
        self._gen_app()
        self._gen_link()
        self._gen_upload()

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

        self._app_deps = ''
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
            self._writeln(f'\t{self._cpp} {self._cpp_flags} {self._inc_dirs} {file} -o {obj}')
            self._app_deps += f'{obj} '
            build_deps += f'{file} '

        self._writeln('')
        self._writeln(f'## {self.target}: build sketch')
        self._writeln(f'{rule}: {build_deps}')
        self._writeln('')

    # --------------------
    def _gen_link(self):
        rule = f'{self.target}-link'
        self.add_rule(rule)

        self._writeln(f'## {self.target}: link sketch and core')
        self._writeln(f'{rule}: {self.target}-core-link {self._hexfile}')
        self._writeln('')

        # creates the ELF
        self._writeln(f'{self._elffile}: {self._app_deps} {self._corelib}')
        self._writeln(f'\t{self._cc} -Os -Wl,--gc-sections -mmcu={self._mcu} -o {self._elffile} {self._app_deps} {self._corelib} -lm')
        self._writeln('')

        # creates the EEP
        self._writeln(f'{self._eepfile}: {self._elffile}')
        self._writeln(f'\t{self._obj_copy} -O ihex -j .eeprom --set-section-flags=.eeprom=alloc,load '
                      f'--no-change-warnings --change-section-lma .eeprom=0 {self._elffile} {self._eepfile}')
        self._writeln('')

        # creates the HEX
        self._writeln(f'{self._hexfile}: {self._elffile} {self._eepfile}')
        self._writeln(f'\t{self._obj_copy} -O ihex -R .eeprom {self._elffile} {self._hexfile}')
        self._writeln('')

    # --------------------
    def _gen_upload(self):
        rule = f'{self.target}-upload'
        # don't add rule

        avrdude_conf = f'{self._avrdude_dir}/avrdude.conf'
        avrdude_protocol = 'arduino'
        avrdude_args = f'-C{avrdude_conf} -p{self._mcu} -c{avrdude_protocol} -P{self.avrdude_port} -b{self.avrdude_baudrate}'

        self._writeln(f'## {self.target}: upload to arduino')
        self._writeln(f'{rule}: {self.target}-link')
        self._writeln(f'\t{self._avrdude} -v {avrdude_args} -D -Uflash:w:{self._hexfile}:i -Ueeprom:w:{self._eepfile}:i')
        self._writeln('')

    # === arduino core related

    # TODO put into separate class?

    # --------------------
    def _gen_core(self):
        rule = f'{self.target}-core'
        self.add_rule(rule)

        # create dst core dir
        core_dir = f'{self.build_dir}/{self._coredir}'
        if not os.path.isdir(core_dir):
            os.makedirs(core_dir, exist_ok=True)

        self._writeln(f'## {self.target}: build arduino core')
        self._writeln(f'{rule}: {self.target}-core-compile {self.target}-core-link')
        self._writeln('')
        self._gen_core_compile()
        self._gen_core_link()
        self._writeln('')

    # --------------------
    def _gen_core_compile(self):
        rule = f'{self.target}-core-compile'
        self.add_rule(rule)

        cpp_files = self._gen_core_cpp_compile()
        c_files = self._gen_core_c_compile()

        # add clean rules
        self.add_clean(f'{self._coredir}/*.o')
        self.add_clean(f'{self._coredir}/*.d')

        src_deps = ''
        for (src, obj) in cpp_files + c_files:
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
            self._writeln(f'\t{self._cpp} {self._cpp_flags} {self._inc_dirs} {src} -o {obj}')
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
            self._writeln(f'\t{self._cc} {self._cc_flags} {self._inc_dirs} {src} -o {obj}')
            self._objs.append(obj)

        self._writeln('')

        return src_files

    # --------------------
    def _gen_core_link(self):
        rule = f'{self.target}-core-link'
        self.add_rule(rule)

        self._writeln(f'## {self.target}: create arduino core library')
        self._writeln(f'{rule}: {self._corelib}')
        self._writeln('')

        obj_deps = ' '.join(self._objs)
        self._writeln(f'{self._corelib}: {obj_deps}')
        self._writeln(f'\trm -f {self.build_dir}/{self._corelib_name}')
        for obj in self._objs:
            self._writeln(f'\t{self._ar} rcs {self._corelib} {obj}')
