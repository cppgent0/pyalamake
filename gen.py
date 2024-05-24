#! /usr/bin/python3
from tools.app import app

app.target = 'tgt_blink'

app.source = [
    'src/blink.cpp',
    'src/common.cpp',
]

app.port = '/dev/ttyUSB0'
app.avrdude_baudrate = 57600

app.makefile()
