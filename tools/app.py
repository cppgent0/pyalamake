import glob
import os


# --------------------
class App:
    # --------------------
    def __init__(self):
        self.fp = None
        self.library_dir = '/usr/share/arduino/hardware/arduino/avr/cores/arduino'
        self.objs = []
        self.app_deps = None

        self._arduino_port = 'unset'
        self._avrdude_baudrate = 0

        self._src_files = []
        self._target = 'unset'

    # --------------------
    @property
    def target(self):
        return self._target

    # --------------------
    @target.setter
    def target(self, val):
        # TODO check it is a string; any invalid chars?
        self._target = val

    # --------------------
    @property
    def source(self):
        return self._src_files

    # --------------------
    @source.setter
    def source(self, val):
        # TODO check it is a list of strings
        self._src_files = val

    # --------------------
    @property
    def port(self):
        return self._arduino_port

    # --------------------
    @port.setter
    def port(self, val):
        self._arduino_port = val

    @property
    def avrdude_baudrate(self):
        return self._avrdude_baudrate

    @avrdude_baudrate.setter
    def avrdude_baudrate(self, val):
        self._avrdude_baudrate = val

    # --------------------
    def makefile(self):
        print('app: makefile')
        with open('Makefile', 'w', encoding='utf-8') as self.fp:
            # TODO replace TARGET with self._target everywhere
            self._writeln(f'TARGET = {self._target}')
            # self._writeln('default: all')
            self._writeln('')
            self._writeln('.PHONY : all clean init build link build_core link_core')
            # has to be first target found or clion can't parse it
            self._writeln('## build all')
            self._writeln('all: init build core link')
            self._writeln('')

            self._gen_args()
            self._gen_init()
            self._gen_help()
            self._gen_core()
            self._gen_app()
            self._gen_link()
            self._gen_upload()
            self._gen_clean()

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
        # TODO allow release as well
        self.build_dir = 'debug'
        os.makedirs(self.build_dir, exist_ok=True)
        self._writeln(f'BUILD_DIR={self.build_dir}')
        self._writeln('')

    # --------------------
    def _gen_init(self):
        self._writeln('## initialize for debug build')
        self._writeln('init:')
        self._writeln('\tmkdir -p debug')
        self._writeln('')

    # --------------------
    def _gen_help(self):
        bslash = '\\'
        fslash = '/'
        openb = '{'
        closeb = '}'
        self._writeln('## this help screen')
        self._writeln(f'help:')
        self._writeln(f'\t@printf "Available targets:{bslash}n"')
        self._writeln(f'\t@awk \'{fslash}^[a-zA-Z{bslash}-{bslash}0-9%:{bslash}{bslash}]+/ {openb} {bslash}')
        self._writeln(f'          helpMessage = match(lastLine, {fslash}^## (.*){fslash}); {bslash}')
        self._writeln(f'          if (helpMessage) {openb} {bslash}')
        self._writeln(f'            helpCommand = $$1; {bslash}')
        self._writeln(f'            helpMessage = substr(lastLine, RSTART + 3, RLENGTH); {bslash}')
        self._writeln(f'            gsub("{bslash}{bslash}{bslash}{bslash}", "", helpCommand); {bslash}')
        self._writeln(f'            gsub(":+$$", "", helpCommand); {bslash}')
        self._writeln(f'            printf "  {bslash}x1b[32;01m%-35s{bslash}x1b[0m %s{bslash}n", helpCommand, helpMessage; {bslash}')
        self._writeln(f'          {closeb} {bslash}')
        self._writeln(f'       {closeb} {bslash}')
        self._writeln(f'       {openb} lastLine = $$0 {closeb}\' $(MAKEFILE_LIST) | sort -u')
        self._writeln(f'\t@printf "{bslash}n"')

    # --------------------
    def _gen_clean(self):
        # TODO add quiet to add "@" on commands
        self._writeln('## clean files')
        self._writeln(f'clean:')
        self._writeln('\trm -f $(BUILD_DIR)/*.o')
        self._writeln('\trm -f $(BUILD_DIR)/*.d')
        self._writeln('\trm -f $(BUILD_DIR)/*.a')
        self._writeln('\trm -f $(BUILD_DIR)/*.hex')
        self._writeln('\trm -f $(BUILD_DIR)/*.eep')
        self._writeln('\trm -f $(BUILD_DIR)/*.elf')
        self._writeln('')

    # --------------------
    def _gen_core(self):
        self._writeln(f'CORELIB=$(BUILD_DIR)/core.a')
        self._writeln('')
        self._writeln('## build core')
        self._writeln(f'core: core_compile core_link')
        self._writeln('')
        self._gen_core_compile()
        self._gen_core_link()
        self._writeln('')

    # --------------------
    def _gen_core_compile(self):
        cpp_files = self._gen_cpp_compile()
        c_files = self._gen_c_compile()

        src_deps = ''
        for (src, obj) in cpp_files + c_files:
            src_deps += f' {src}'

        self._writeln('## compile core source files')
        self._writeln(f'core_compile: {src_deps}')
        self._writeln('')

    # --------------------
    def _gen_cpp_compile(self):
        src_files = []
        for file in glob.glob(f'{self.library_dir}/*.cpp', recursive=True):
            src = file.replace(self.library_dir, '$(LIBRARY_DIR)')
            obj = file.replace(self.library_dir, '$(BUILD_DIR)') + '.o'
            src_files.append((src, obj))

        for src, obj in src_files:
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
            self._writeln(f'{obj}: {src}')
            self._writeln(f'\t$(CC) $(CC_FLAGS) $(INCLUDE_FILES) {src} -o {obj}')
            self.objs.append(obj)

        self._writeln('')

        return src_files

    # --------------------
    def _gen_core_link(self):
        self._writeln('## create core library')
        self._writeln('core_link: $(CORELIB)')
        self._writeln('')

        obj_deps = ' '.join(self.objs)
        self._writeln(f'$(CORELIB): {obj_deps}')
        self._writeln(f'\trm -f $(BUILD_DIR)/core.a')
        for obj in self.objs:
            self._writeln(f'\t$(AR) rcs $(CORELIB) {obj}')

    # --------------------
    def _gen_app(self):
        self.app_deps = ''
        build_deps = ''
        for file in self._src_files:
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
        self._writeln('## build sketch')
        self._writeln(f'build: {build_deps}')
        self._writeln('')

    # --------------------
    def _gen_link(self):
        self._writeln('ELF = $(BUILD_DIR)/$(TARGET).elf')
        self._writeln('EEP = $(BUILD_DIR)/$(TARGET).eep')
        self._writeln('HEX = $(BUILD_DIR)/$(TARGET).hex')
        self._writeln('')
        self._writeln('## link sketch and core')
        self._writeln('link: $(APPLIB) core_link $(HEX)')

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
        self._writeln('AVRDUDE_DIR = /usr/share/arduino/hardware/tools')
        self._writeln('AVRDUDE = $(AVRDUDE_DIR)/avrdude')
        self._writeln('AVRDUDE_CONF = $(AVRDUDE_DIR)/avrdude.conf')
        self._writeln('AVRDUDE_PROTOCOL = arduino')
        self._writeln('AVRDUDE_ARGS = -C$(AVRDUDE_CONF) -p$(MCU) -c$(AVRDUDE_PROTOCOL) '
                      f'-P{self._arduino_port} -b{self._avrdude_baudrate}')
        self._writeln('')
        self._writeln('## upload to arduino')
        self._writeln('upload: link')
        self._writeln('\t$(AVRDUDE) -v $(AVRDUDE_ARGS) -D -Uflash:w:$(HEX):i -Ueeprom:w:$(EEP):i')
        self._writeln('')

    # --------------------
    def _writeln(self, line):
        self.fp.write(line + '\n')


# TODO rename to a cool name
app = App()
