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

        # TODO move these?
        self.library_dir = '/usr/share/arduino/hardware/arduino/avr/cores/arduino'
        self.objs = []
        self.app_deps = None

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
        self._gen_args()
        self._gen_init()
        self._gen_core()
        self._gen_app()
        self._gen_link()
        self._gen_upload()

    # --------------------
    def _gen_args(self):
        # where you installed Arduino
        self._writeln('ARDUINO_DIR = /usr/share/arduino')
        self._writeln('')
        # various tools
        self._writeln('CC = $(ARDUINO_DIR)/hardware/tools/avr/bin/avr-gcc')
        self._writeln('CPP = $(ARDUINO_DIR)/hardware/tools/avr/bin/avr-g++')
        self._writeln('AR = $(ARDUINO_DIR)/hardware/tools/avr/bin/avr-ar')
        self._writeln('OBJ_COPY = $(ARDUINO_DIR)/hardware/tools/avr/bin/avr-objcopy')
        self._writeln('')
        # compile flags for avr-g++ and avr-gcc for Nano
        self._writeln('F_CPU = 16000000')
        self._writeln('MCU = atmega328p')
        self._writeln('')

        # compile flags
        self._writeln('GENERAL_FLAGS = -c -g -Os -Wall -ffunction-sections -fdata-sections '
                      '-mmcu=$(MCU) -DF_CPU=$(F_CPU)L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106')
        self._writeln('CPP_FLAGS = $(GENERAL_FLAGS) -fno-exceptions -std=c++11')
        self._writeln('CC_FLAGS  = $(GENERAL_FLAGS)')

        # include directories
        self._writeln('INCLUDE_FILES = '
                      '"-I$(ARDUINO_DIR)/hardware/arduino/avr/cores/arduino" '
                      '"-I$(ARDUINO_DIR)/hardware/arduino/avr/variants/standard" '
                      '"-Isrc" '
                      )
        # library sources
        self._writeln('LIBRARY_DIR = $(ARDUINO_DIR)/hardware/arduino/avr/cores/arduino')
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
    def _gen_core(self):
        rule = f'{self.target}-core'
        self.add_rule(rule)

        self._writeln(f'CORELIB=$(BUILD_DIR)/core.a')
        self._writeln('')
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

        cpp_files = self._gen_cpp_compile()
        c_files = self._gen_c_compile()

        src_deps = ''
        for (src, obj) in cpp_files + c_files:
            src_deps += f' {src}'

        self._writeln(f'## {self.target}: compile arduino core source files')
        self._writeln(f'{rule}: {src_deps}')
        self._writeln('')

    # --------------------
    def _gen_cpp_compile(self):
        src_files = []
        for file in glob.glob(f'{self.library_dir}/*.cpp', recursive=True):
            src = file.replace(self.library_dir, '$(LIBRARY_DIR)')
            obj = file.replace(self.library_dir, '$(BUILD_DIR)') + '.o'
            src_files.append((src, obj))

        for src, obj in src_files:
            # TODO how to do these without conflict across targets?
            self._writeln(f'{obj}: {src}')
            self._writeln(f'\t$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) {src} -o {obj}')
            self.objs.append(obj)

        self._writeln('')

        return src_files

    # --------------------
    def _gen_c_compile(self):
        src_files = []
        for file in glob.glob(f'{self.library_dir}/*.c', recursive=True):
            src = file.replace(self.library_dir, '$(LIBRARY_DIR)')
            obj = file.replace(self.library_dir, '$(BUILD_DIR)') + '.o'
            src_files.append((src, obj))

        for src, obj in src_files:
            # TODO how to do these without conflict across targets
            self._writeln(f'{obj}: {src}')
            self._writeln(f'\t$(CC) $(CC_FLAGS) $(INCLUDE_FILES) {src} -o {obj}')
            self.objs.append(obj)

        self._writeln('')

        return src_files

    # --------------------
    def _gen_core_link(self):
        rule = f'{self.target}-core-link'
        self.add_rule(rule)

        self._writeln(f'## {self.target}: create arduino core library')
        self._writeln(f'{rule}: $(CORELIB)')
        self._writeln('')

        obj_deps = ' '.join(self.objs)
        self._writeln(f'$(CORELIB): {obj_deps}')
        self._writeln(f'\trm -f $(BUILD_DIR)/core.a')
        for obj in self.objs:
            self._writeln(f'\t$(AR) rcs $(CORELIB) {obj}')

    # --------------------
    def _gen_app(self):
        rule = f'{self.target}-build'
        self.add_rule(rule)

        self.app_deps = ''
        build_deps = ''
        for file in self.source:
            obj = f'$(BUILD_DIR)/{file}.o'
            objpath = obj.replace('$(BUILD_DIR)', self.build_dir)
            dst_dir = os.path.dirname(objpath)
            if not os.path.isdir(dst_dir):
                os.makedirs(dst_dir, exist_ok=True)
            # TODO can this be moved to makefile in init: target?

            self._writeln(f'{obj}: {file}')
            self._writeln(f'\t$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) {file} -o {obj}')
            self.app_deps += f'{obj} '
            build_deps += f'{file} '
        self._writeln('')
        self._writeln(f'## {self.target}: build sketch')
        self._writeln(f'{rule}: {build_deps}')
        self._writeln('')

    # --------------------
    def _gen_link(self):
        rule = f'{self.target}-link'
        self.add_rule(rule)

        self._writeln(f'ELF = $(BUILD_DIR)/{self.target}.elf')
        self._writeln(f'EEP = $(BUILD_DIR)/{self.target}.eep')
        self._writeln(f'HEX = $(BUILD_DIR)/{self.target}.hex')
        self._writeln('')
        self._writeln(f'## {self.target}: link sketch and core')
        self._writeln(f'{rule}: $(APPLIB) {self.target}-core-link $(HEX)')

        # creates the ELF
        self._writeln('')
        self._writeln(f'$(ELF): {self.app_deps}')
        self._writeln(f'\t$(CC) -Os -Wl,--gc-sections -mmcu=$(MCU) -o $(ELF) {self.app_deps} $(CORELIB) -lm')

        # creates the EEP
        self._writeln('')
        self._writeln('$(EEP): $(APPLIB)')
        self._writeln('\t$(OBJ_COPY) -O ihex -j .eeprom --set-section-flags=.eeprom=alloc,load '
                      '--no-change-warnings --change-section-lma .eeprom=0 $(ELF) $(EEP)')

        # creates the HEX
        self._writeln('')
        self._writeln('$(HEX): $(APPLIB) $(ELF) $(EEP)')
        self._writeln('\t$(OBJ_COPY) -O ihex -R .eeprom $(ELF) $(HEX)')
        self._writeln('')

    # --------------------
    def _gen_upload(self):
        rule = f'{self.target}-upload'
        # don't add rule

        self._writeln('AVRDUDE_DIR = /usr/share/arduino/hardware/tools')
        self._writeln('AVRDUDE = $(AVRDUDE_DIR)/avrdude')
        self._writeln('AVRDUDE_CONF = $(AVRDUDE_DIR)/avrdude.conf')
        self._writeln('AVRDUDE_PROTOCOL = arduino')
        self._writeln('AVRDUDE_ARGS = -C$(AVRDUDE_CONF) -p$(MCU) -c$(AVRDUDE_PROTOCOL) '
                      f'-P{self.avrdude_port} -b{self.avrdude_baudrate}')
        self._writeln('')
        self._writeln(f'## {self.target}: upload to arduino')
        self._writeln(f'{rule}: {self.target}-link')
        self._writeln('\t$(AVRDUDE) -v $(AVRDUDE_ARGS) -D -Uflash:w:$(HEX):i -Ueeprom:w:$(EEP):i')
        self._writeln('')
