#! /usr/bin/python3
from alamake.alamake import alamake

# === arduino blink
blink = alamake.create('blink', 'arduino')
blink.add_source([
    'src/blink.cpp',
    'src/common.cpp',
])

# TODO add board_id
blink.set_avrdude_port('/dev/ttyUSB0')
blink.set_avrdude_baudrate(57600)

# === arduino blink2
blink2 = alamake.create('blink2', 'arduino')
blink2.add_source([
    'src2/blink.cpp',
])
blink2.set_avrdude_port('/dev/ttyUSB0')
blink2.set_avrdude_baudrate(57600)

# === hello
hello = alamake.create('hello', 'cpp')
hello.add_source([
    'src/hello.cpp',
])

# TODO create ut target
# ut = app.create('ut', 'gtest')

# app.target = 'tgt_blink'
#
# app.source = [
#     'src/blink.cpp',
#     'src/common.cpp',
# ]
#
# app.port = '/dev/ttyUSB0'
# app.avrdude_baudrate = 57600

# generate makefiles for all targets
alamake.makefile()
