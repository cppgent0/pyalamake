#! /usr/bin/python3
from src.pyalamake import alamake

# === arduino core1 - Nano
sh1 = alamake.create_arduino_shared()
sh1.set_boardid('nano-atmega328old')
sh1.set_avrdude_port('/dev/ttyUSB0')
core1 = alamake.create('core1', 'arduino-core', shared=sh1)
blink1 = alamake.create('blink1', 'arduino', shared=sh1)
blink1.add_sources(
    [
        'src2/blink.cpp',
    ]
)
blink1.add_include_directories(['src2'])

# === arduino core2 - Uno
sh2 = alamake.create_arduino_shared()
sh2.set_boardid('uno')
sh2.set_avrdude_port('/dev/ttyACM0')
core2 = alamake.create('core2', 'arduino-core', shared=sh2)
blink2 = alamake.create('blink2', 'arduino', shared=sh2)
blink2.add_sources(
    [
        'src2/blink.cpp',
    ]
)
blink2.add_include_directories(['src2'])

# === arduino core3 - Mega
sh3 = alamake.create_arduino_shared()
sh3.set_boardid('megaadk')
sh3.set_avrdude_port('/dev/ttyACM1')
core3 = alamake.create('core3', 'arduino-core', shared=sh3)
blink3 = alamake.create('blink3', 'arduino', shared=sh3)
blink3.add_sources(
    [
        'src2/blink.cpp',
    ]
)
blink3.add_include_directories(['src2'])

# === generate makefile for all targets
alamake.makefile()
