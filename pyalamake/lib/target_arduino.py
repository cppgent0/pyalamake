import json
import os
from dataclasses import dataclass

from pyalamake.lib.svc import svc
from pyalamake.lib.target_base import TargetBase


# --------------------
class TargetArduino(TargetBase):
    # --------------------
    @classmethod
    def create(cls, targets, target_name):
        @dataclass
        class shared_info:  # pylint: disable=invalid-name
            arduino_dir = '/usr/share/arduino'
            cpp = 'avr-g++'
            cc = 'avr-gcc'
            ar = 'avr-ar'
            obj_copy = 'avr-objcopy'
            avrdude_dir = '/usr/share/arduino/hardware/tools'
            avrdude = 'avrdude'  # default for uno

            # /usr/share/arduino/hardware/arduino/avr/boards.txt
            f_cpu = '16000000' # default for uno
            mcu = 'atmega328p'  # default for uno
            common_flags = f'-c -g -Os -Wall -ffunction-sections -fdata-sections ' \
                           f'-mmcu={mcu} -DF_CPU={f_cpu}L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106'
            cpp_flags = f'{common_flags} -fno-exceptions -std=c++11'
            cc_flags = common_flags
            corelib = None
            corelib_name = 'arduino-core.a'
            core_includes = [
                f'{arduino_dir}/hardware/arduino/avr/cores/arduino',
                f'{arduino_dir}/hardware/arduino/avr/variants/standard',
            ]

        exists = False
        core_name = 'arduino-core'
        for tgt in targets:
            if core_name == tgt.target:
                exists = True
                svc.log.line(f'{core_name}: already created, skipping')
                shared_info = tgt.shared_info
                break

        if not exists:
            svc.log.line(f'create: {core_name}')
            from .target_arduino_core import TargetArduinoCore
            core = TargetArduinoCore(core_name)
            core.set_shared_info(shared_info)
            targets.append(core)

        # at this point: core exists. Either the first arduino created it, or it just got created now
        # either way, there is only one shared_info dict. It is either shared with all previous arduino's
        # or it was created now.

        impl = TargetArduino(target_name)
        impl.set_shared_info(shared_info)
        targets.append(impl)

        return impl

    # --------------------
    def __init__(self, target_name):
        super().__init__(target_name)

        self._shared_info = None
        self._boardid = 'uno'

        self._avrdude_port = 'unset'
        self._avrdude_baudrate = 115200  # default for uno

        # these need to be set below
        self._elffile = None
        self._eepfile = None
        self._hexfile = None
        self._app_deps = None

    # --------------------
    @property
    def target_type(self):
        return 'arduino'

    # --------------------
    def _update_inc_dirs(self):
        super()._update_inc_dirs()
        for incdir in self.shared_info.core_includes:
            self._inc_dirs += f' "-I{incdir}" '

    # --------------------
    @property
    def shared_info(self):
        return self._shared_info

    # --------------------
    def set_shared_info(self, shared_info):
        self._shared_info = shared_info
        self._update_inc_dirs()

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
    def print_board_list(self):
        boards = self._get_board_json()
        svc.log.line('Available boards:')
        for name, info in boards.items():
            svc.log.line(f'   {name: <20}: {info["fullname"]}')

    # --------------------
    def _get_board_json(self):
        path = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'boards.json')
        with open(path, 'r', encoding='utf-8') as fp:
            boards = json.load(fp)
            return boards

    # --------------------
    def set_boardid(self, boardid):
        boards = self._get_board_json()
        if boardid not in boards:
            svc.abort(f'invalid boardid: {boardid}')

        self._boardid = boardid
        info = boards[self._boardid]
        # set values based on board id
        self.shared_info.f_cpu = info['build.f_cpu']
        self.shared_info.f_cpu = info['build.mcu']
        self.shared_info.avrdude = info['upload.tool']
        self._avrdude_baudrate = info['upload.speed']

    # --------------------
    def gen_target(self):
        svc.log.highlight(f'gen target {self.target}, type:{self.target_type}')
        svc.log.line(f'   port     : {self.avrdude_port}')
        svc.log.line(f'   baud_rate: {self.avrdude_baudrate}')
        # TODO boardid

        self._elffile = f'{self.build_dir}/{self.target}.elf'
        self.add_clean(f'{self.target}.elf')

        self._eepfile = f'{self.build_dir}/{self.target}.eep'
        self.add_clean(f'{self.target}.eep')

        self._hexfile = f'{self.build_dir}/{self.target}.hex'
        self.add_clean(f'{self.target}.hex')

        self._gen_args()
        self._gen_init()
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
        for file in self.sources:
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
            self._writeln(f'\t{self.shared_info.cpp} {self.shared_info.cpp_flags} {self._inc_dirs} {file} -o {obj}')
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
        self._writeln(f'{rule}: arduino-core {self._hexfile}')
        self._writeln('')

        # creates the ELF
        self._writeln(f'{self._elffile}: {self._app_deps} {self.shared_info.corelib}')
        self._writeln(f'\t{self.shared_info.cc} -Os -Wl,--gc-sections -mmcu={self.shared_info.mcu} '
                      f'-o {self._elffile} {self._app_deps} {self.shared_info.corelib} -lm')
        self._writeln('')

        # creates the EEP
        self._writeln(f'{self._eepfile}: {self._elffile}')
        self._writeln(f'\t{self.shared_info.obj_copy} -O ihex -j .eeprom --set-section-flags=.eeprom=alloc,load '
                      f'--no-change-warnings --change-section-lma .eeprom=0 {self._elffile} {self._eepfile}')
        self._writeln('')

        # creates the HEX
        self._writeln(f'{self._hexfile}: {self._elffile} {self._eepfile}')
        self._writeln(f'\t{self.shared_info.obj_copy} -O ihex -R .eeprom {self._elffile} {self._hexfile}')
        self._writeln('')

    # --------------------
    def _gen_upload(self):
        rule = f'{self.target}-upload'
        # don't add rule

        avrdude_conf = f'{self.shared_info.avrdude_dir}/avrdude.conf'
        avrdude_protocol = 'arduino'
        avrdude_args = f'-C{avrdude_conf} -p{self.shared_info.mcu} -c{avrdude_protocol} -P{self.avrdude_port} -b{self.avrdude_baudrate}'

        self._writeln(f'## {self.target}: upload to arduino')
        self._writeln(f'{rule}: {self.target}-link')
        self._writeln(f'\t{self.shared_info.avrdude} -v {avrdude_args} -D -Uflash:w:{self._hexfile}:i -Ueeprom:w:{self._eepfile}:i')
        self._writeln('')
