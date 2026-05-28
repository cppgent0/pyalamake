# import serial
# import time

import os
import platform
import struct
import sys
from pathlib import Path

print(f'     Python Arch: {platform.architecture()[0]}')
print(f'     Struct Arch: {struct.calcsize("P") * 8}-bit')

if sys.platform == 'win32':
    dll_path = Path(__file__).parent / 'debug' / 'pydir'
    os.add_dll_directory(str(dll_path.resolve()))
    # also requires winpthread and other dlls
    os.add_dll_directory('C:/msys64/ucrt64/bin')
from debug.pydir import example  # noqa: E402


# --------------------
## automate testing of the arduino app
class App:
    # --------------------
    ## constructor
    def __init__(self):
        ## reference to the serial port
        # self._ser = None
        pass

    # --------------------
    ## initialize
    #
    # @return None
    def init(self):
        # if pyosal.os_name == 'macos':
        #     port = '/dev/tty.usbserial-113240'
        # else:
        #     port = '/dev/ttyUSB0'
        # self._ser = serial.Serial(port, 115_200)
        pass

    # --------------------
    ## terminate
    #
    # @return None
    def term(self):
        # print()
        pass

        # close it
        # self._ser.close()

    # --------------------
    ## send a message to the arduino and get the response back.
    # should just echo the incoming message
    #
    # @return None
    def run(self):
        example.cvar.foo_int = 2
        example.cvar.foo_double = 3
        print(f'     python foo_int:    {example.cvar.foo_int}')
        print(f'     python foo_double: {example.cvar.foo_double}')
        print(f'     python sum:        {example.cvar.foo_int + example.cvar.foo_double}')

        # self._read_response()
        #
        # msg = 'Hello World!'
        # for ch in msg:
        #     self._ser.write(ch.encode('utf-8'))
        #     time.sleep(0.1)
        #     self._read_response()
        #
        # ch = 'b'  # blink 3 times
        # self._ser.write(ch.encode('utf-8'))
        # for _ in range(1 + 3):  # 1 for the 'b' and 3 lines for the blinks
        #     self._read_response()

    # # --------------------
    # ## Read response from arduino
    # #
    # # @return None
    # def _read_response(self):
    #     while True:
    #         # get the next byte
    #         ch = self._ser.read(size=1)
    #
    #         # if we got nothing from the Arduino,
    #         # it may have timed out, try again
    #         if not ch:
    #             continue
    #
    #         # the response ends on a linefeed from the Arduino
    #         if ch == b'\r':
    #             break
    #
    #         # print the character as a character (not a byte) on your PC
    #         print(ch.decode('utf-8'), end='')


# --------------------
### MAIN
def main():
    app = App()
    app.init()
    app.run()
    app.term()


main()
