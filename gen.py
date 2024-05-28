#! /usr/bin/python3
from pyalamake.lib.pyalamake import alamake

# === arduino blink
blink = alamake.create('blink', 'arduino')
blink.add_sources([
    'src/blink.cpp',
    'src/common.cpp',
])
blink.add_include_directories(['src'])
# TODO add board_id
blink.set_avrdude_port('/dev/ttyUSB0')
blink.set_avrdude_baudrate(57600)

# === arduino blink2
blink2 = alamake.create('blink2', 'arduino')
blink2.add_sources([
    'src2/blink.cpp',
])
blink2.add_include_directories(['src2'])
# TODO add board_id
blink2.set_avrdude_port('/dev/ttyUSB0')
blink2.set_avrdude_baudrate(57600)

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
