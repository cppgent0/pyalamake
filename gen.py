#! /usr/bin/python3
from tools.app import app

blink = app.create('blink', 'arduino')
blink.add_source([
    'src/blink.cpp',
    'src/common.cpp',
])

blink.set_avrdude_port('/dev/ttyUSB0')
blink.set_avrdude_baudrate(57600)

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

# TODO generate makefile all targets
app.makefile()
