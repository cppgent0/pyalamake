import json
import os

from .svc import svc


# --------------------
class ArduinoShared:
    # set by user
    boardid = None
    avrdude_port = None

    # these are from /usr/share/arduino/hardware/arduino/avr/boards.txt
    f_cpu = None
    mcu = None
    avrdude = None
    avrdude_baudrate = None
    avrdude_protocol = None
    # these are derived from the above
    common_flags = None
    cpp_flags = None
    cc_flags = None

    arduino_dir = '/usr/share/arduino'
    cpp = 'avr-g++'
    cc = 'avr-gcc'
    ar = 'avr-ar'
    obj_copy = 'avr-objcopy'
    avrdude_dir = '/usr/share/arduino/hardware/tools'

    # TODO temp.
    corelib = None
    corelib_name = 'arduino-core.a'
    core_includes = [
        f'{arduino_dir}/hardware/arduino/avr/cores/arduino',
        f'{arduino_dir}/hardware/arduino/avr/variants/standard',
    ]

    # --------------------
    def set_avrdude_port(self, val):
        self.avrdude_port = val

    # --------------------
    def set_avrdude_baudrate(self, val):
        self.avrdude_baudrate = val

    # --------------------
    def print_board_list(self):
        boards = self._get_board_json()
        svc.log.line('Available boards:')
        for name, info in boards.items():
            svc.log.line(f'   {name: <20}: {info["fullname"]}')

    # --------------------
    def check(self):
        errs = 0
        # TODO refactor
        if self.boardid is None:
            errs += 1
            svc.log.err('arduino: boardid is not set')
        if self.avrdude_baudrate is None:
            errs += 1
            svc.log.err('arduino: avrdude_baudrate is not set')
        if self.avrdude_port is None:
            errs += 1
            svc.log.err('arduino: avrdude_port is not set')
        if self.f_cpu is None:
            errs += 1
            svc.log.err('arduino: f_cpu is not set')
        if self.mcu is None:
            errs += 1
            svc.log.err('arduino: mcu is not set')
        if self.avrdude is None:
            errs += 1
            svc.log.err('arduino: avrdude is not set')
        if self.common_flags is None:
            errs += 1
            svc.log.err('arduino: common_flags is not set')
        if self.cpp_flags is None:
            errs += 1
            svc.log.err('arduino: cpp_flags is not set')
        if self.cc_flags is None:
            errs += 1
            svc.log.err('arduino: cc_flags is not set')

        if errs > 0:
            svc.abort('arduino: resolve errors')

    # --------------------
    def set_boardid(self, boardid):
        info = self._get_board_info(boardid)
        self.boardid = boardid

        # set values based on board id
        self.f_cpu = info['build.f_cpu']
        self.mcu = info['build.mcu']
        self.avrdude = info['upload.tool']
        self.avrdude_baudrate = info['upload.speed']
        self.avrdude_protocol = info['upload.protocol']

        self.common_flags = f'-c -g -Os -Wall -ffunction-sections -fdata-sections ' \
                            f'-mmcu={self.mcu} -DF_CPU={self.f_cpu}L ' \
                            '-MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106'
        self.cpp_flags = f'{self.common_flags} -fno-exceptions -std=c++11'
        self.cc_flags = self.common_flags

    # --------------------
    def _get_board_info(self, boardid):
        boards = self._get_board_json()
        if boardid not in boards:
            svc.abort(f'ardunio: invalid boardid: {boardid}')

        info = boards[boardid]
        return info

    # --------------------
    def _get_board_json(self):
        path = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'boards.json')
        with open(path, 'r', encoding='utf-8') as fp:
            boards = json.load(fp)
            return boards
