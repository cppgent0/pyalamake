#! /usr/bin/python3
from pyalamake.lib.pyalamake import alamake

sh1 = alamake.create_arduino_shared()
# sh1.set_boardid('nano-atmega328old')
# sh1.set_boardid('uno')
sh1.set_boardid('megaadk')
if sh1.boardid in ['uno', 'megaadk']:
    sh1.set_avrdude_port('/dev/ttyACM0')
else:
    sh1.set_avrdude_port('/dev/ttyUSB0')

sh1.check()

# === arduino core

# === common arduino - both arduino images are the same board
# alamake.arduino.set_boardid('nano-atmega328old')
# # alamake.arduino.set_boardid('uno')
# # alamake.arduino.set_boardid('megaadk')
# if alamake.arduino.boardid in ['uno', 'megaadk']:
#     alamake.arduino.set_avrdude_port('/dev/ttyACM0')
# else:
#     alamake.arduino.set_avrdude_port('/dev/ttyUSB0')

# === arduino blink
blink = alamake.create('blink', 'arduino', shared=sh1)
blink.add_sources([
    'src/blink.cpp',
    'src/common.cpp',
])
blink.add_include_directories(['src'])

# === arduino blink2
blink2 = alamake.create('blink2', 'arduino')
blink2.add_sources([
    'src2/blink.cpp',
])
blink2.add_include_directories(['src2'])

# === hello
hello = alamake.create('hello', 'cpp')
hello.add_include_directories(['src'])
hello.add_sources([
    'src/hello.cpp',
])

# === gtest
ut = alamake.create('ut', 'gtest')

ut.add_include_directories([
    'src2',
    'ut/mock_arduino',
])

ut.add_sources([
    'ut/mock_arduino/mock_arduino.cpp',
    'ut/ut_test1.cpp',
])

ut.add_coverage(['src2'])

# === generate makefiles for all targets
alamake.makefile()
