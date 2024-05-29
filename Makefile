.PHONY : all clean help  arduino-core arduino-core-compile arduino-core-link blink blink-init blink-build blink-link blink2 blink2-init blink2-build blink2-link hello hello-init hello-build hello-link ut ut-init ut-build ut-link
## build all
all:  arduino-core arduino-core-compile arduino-core-link blink blink-init blink-build blink-link blink2 blink2-init blink2-build blink2-link hello hello-init hello-build hello-link ut ut-init ut-build ut-link
## build arduino-core
arduino-core: arduino-core-compile arduino-core-link
## build blink
blink: blink-init blink-build blink-link
## build blink2
blink2: blink2-init blink2-build blink2-link
## build hello
hello: hello-init hello-build hello-link
## build ut
ut: ut-init ut-build ut-link

# ==== arduino-core
debug/arduino_core/Stream.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/Stream.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/Stream.cpp -o debug/arduino_core/Stream.cpp.o
debug/arduino_core/WMath.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/WMath.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/WMath.cpp -o debug/arduino_core/WMath.cpp.o
debug/arduino_core/HardwareSerial3.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial3.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial3.cpp -o debug/arduino_core/HardwareSerial3.cpp.o
debug/arduino_core/main.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/main.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/main.cpp -o debug/arduino_core/main.cpp.o
debug/arduino_core/Print.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/Print.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/Print.cpp -o debug/arduino_core/Print.cpp.o
debug/arduino_core/IPAddress.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/IPAddress.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/IPAddress.cpp -o debug/arduino_core/IPAddress.cpp.o
debug/arduino_core/PluggableUSB.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/PluggableUSB.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/PluggableUSB.cpp -o debug/arduino_core/PluggableUSB.cpp.o
debug/arduino_core/HardwareSerial2.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial2.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial2.cpp -o debug/arduino_core/HardwareSerial2.cpp.o
debug/arduino_core/new.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/new.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/new.cpp -o debug/arduino_core/new.cpp.o
debug/arduino_core/USBCore.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/USBCore.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/USBCore.cpp -o debug/arduino_core/USBCore.cpp.o
debug/arduino_core/HardwareSerial1.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial1.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial1.cpp -o debug/arduino_core/HardwareSerial1.cpp.o
debug/arduino_core/WString.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/WString.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/WString.cpp -o debug/arduino_core/WString.cpp.o
debug/arduino_core/CDC.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/CDC.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/CDC.cpp -o debug/arduino_core/CDC.cpp.o
debug/arduino_core/HardwareSerial0.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial0.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial0.cpp -o debug/arduino_core/HardwareSerial0.cpp.o
debug/arduino_core/HardwareSerial.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial.cpp -o debug/arduino_core/HardwareSerial.cpp.o
debug/arduino_core/Tone.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/Tone.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/Tone.cpp -o debug/arduino_core/Tone.cpp.o
debug/arduino_core/abi.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/abi.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/abi.cpp -o debug/arduino_core/abi.cpp.o

debug/arduino_core/wiring_shift.c.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_shift.c
	avr-gcc -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_shift.c -o debug/arduino_core/wiring_shift.c.o
debug/arduino_core/hooks.c.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/hooks.c
	avr-gcc -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/hooks.c -o debug/arduino_core/hooks.c.o
debug/arduino_core/wiring_analog.c.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_analog.c
	avr-gcc -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_analog.c -o debug/arduino_core/wiring_analog.c.o
debug/arduino_core/wiring_pulse.c.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_pulse.c
	avr-gcc -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_pulse.c -o debug/arduino_core/wiring_pulse.c.o
debug/arduino_core/wiring.c.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring.c
	avr-gcc -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring.c -o debug/arduino_core/wiring.c.o
debug/arduino_core/wiring_digital.c.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_digital.c
	avr-gcc -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_digital.c -o debug/arduino_core/wiring_digital.c.o
debug/arduino_core/WInterrupts.c.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/WInterrupts.c
	avr-gcc -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /usr/share/arduino/hardware/arduino/avr/cores/arduino/WInterrupts.c -o debug/arduino_core/WInterrupts.c.o

## arduino-core: compile arduino core source files
arduino-core-compile:  /usr/share/arduino/hardware/arduino/avr/cores/arduino/Stream.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/WMath.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial3.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/main.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/Print.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/IPAddress.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/PluggableUSB.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial2.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/new.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/USBCore.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial1.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/WString.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/CDC.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial0.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/Tone.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/abi.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_shift.c /usr/share/arduino/hardware/arduino/avr/cores/arduino/hooks.c /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_analog.c /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_pulse.c /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring.c /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_digital.c /usr/share/arduino/hardware/arduino/avr/cores/arduino/WInterrupts.c

## arduino-core: create arduino core library
arduino-core-link: debug/arduino-core.a

debug/arduino-core.a: debug/arduino_core/Stream.cpp.o debug/arduino_core/WMath.cpp.o debug/arduino_core/HardwareSerial3.cpp.o debug/arduino_core/main.cpp.o debug/arduino_core/Print.cpp.o debug/arduino_core/IPAddress.cpp.o debug/arduino_core/PluggableUSB.cpp.o debug/arduino_core/HardwareSerial2.cpp.o debug/arduino_core/new.cpp.o debug/arduino_core/USBCore.cpp.o debug/arduino_core/HardwareSerial1.cpp.o debug/arduino_core/WString.cpp.o debug/arduino_core/CDC.cpp.o debug/arduino_core/HardwareSerial0.cpp.o debug/arduino_core/HardwareSerial.cpp.o debug/arduino_core/Tone.cpp.o debug/arduino_core/abi.cpp.o debug/arduino_core/wiring_shift.c.o debug/arduino_core/hooks.c.o debug/arduino_core/wiring_analog.c.o debug/arduino_core/wiring_pulse.c.o debug/arduino_core/wiring.c.o debug/arduino_core/wiring_digital.c.o debug/arduino_core/WInterrupts.c.o
	rm -f debug/arduino-core.a
	avr-ar rcs debug/arduino-core.a debug/arduino_core/Stream.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/WMath.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/HardwareSerial3.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/main.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/Print.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/IPAddress.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/PluggableUSB.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/HardwareSerial2.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/new.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/USBCore.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/HardwareSerial1.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/WString.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/CDC.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/HardwareSerial0.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/HardwareSerial.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/Tone.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/abi.cpp.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/wiring_shift.c.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/hooks.c.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/wiring_analog.c.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/wiring_pulse.c.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/wiring.c.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/wiring_digital.c.o
	avr-ar rcs debug/arduino-core.a debug/arduino_core/WInterrupts.c.o

## arduino-core-clean: clean files in this target
arduino-core-clean:
	rm -f debug/arduino-core.a
	rm -f debug/arduino_core/*.o
	rm -f debug/arduino_core/*.d

# ==== blink

## blink: initialize for debug build
blink-init:
	mkdir -p debug

debug/src/blink.cpp.o: src/blink.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-Isrc"  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  src/blink.cpp -o debug/src/blink.cpp.o
debug/src/common.cpp.o: src/common.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-Isrc"  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  src/common.cpp -o debug/src/common.cpp.o

## blink: build sketch
blink-build: src/blink.cpp src/common.cpp 

## blink: link sketch and core
blink-link: arduino-core debug/blink.hex

debug/blink.elf: debug/src/blink.cpp.o debug/src/common.cpp.o  debug/arduino-core.a
	avr-gcc -Os -Wl,--gc-sections -mmcu=atmega328p -o debug/blink.elf debug/src/blink.cpp.o debug/src/common.cpp.o  debug/arduino-core.a -lm

debug/blink.eep: debug/blink.elf
	avr-objcopy -O ihex -j .eeprom --set-section-flags=.eeprom=alloc,load --no-change-warnings --change-section-lma .eeprom=0 debug/blink.elf debug/blink.eep

debug/blink.hex: debug/blink.elf debug/blink.eep
	avr-objcopy -O ihex -R .eeprom debug/blink.elf debug/blink.hex

## blink: upload to arduino
blink-upload: blink-link
	avrdude -v -C/usr/share/arduino/hardware/tools/avrdude.conf -patmega328p -carduino -P/dev/ttyUSB0 -b57600 -D -Uflash:w:debug/blink.hex:i -Ueeprom:w:debug/blink.eep:i

## blink-clean: clean files in this target
blink-clean:
	rm -f debug/blink.elf
	rm -f debug/blink.eep
	rm -f debug/blink.hex
	rm -f debug/src/*.o
	rm -f debug/src/*.d

# ==== blink2

## blink2: initialize for debug build
blink2-init:
	mkdir -p debug

debug/src2/blink.cpp.o: src2/blink.cpp
	avr-g++ -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -std=c++11  "-Isrc2"  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  src2/blink.cpp -o debug/src2/blink.cpp.o

## blink2: build sketch
blink2-build: src2/blink.cpp 

## blink2: link sketch and core
blink2-link: arduino-core debug/blink2.hex

debug/blink2.elf: debug/src2/blink.cpp.o  debug/arduino-core.a
	avr-gcc -Os -Wl,--gc-sections -mmcu=atmega328p -o debug/blink2.elf debug/src2/blink.cpp.o  debug/arduino-core.a -lm

debug/blink2.eep: debug/blink2.elf
	avr-objcopy -O ihex -j .eeprom --set-section-flags=.eeprom=alloc,load --no-change-warnings --change-section-lma .eeprom=0 debug/blink2.elf debug/blink2.eep

debug/blink2.hex: debug/blink2.elf debug/blink2.eep
	avr-objcopy -O ihex -R .eeprom debug/blink2.elf debug/blink2.hex

## blink2: upload to arduino
blink2-upload: blink2-link
	avrdude -v -C/usr/share/arduino/hardware/tools/avrdude.conf -patmega328p -carduino -P/dev/ttyUSB0 -b57600 -D -Uflash:w:debug/blink2.hex:i -Ueeprom:w:debug/blink2.eep:i

## blink2-clean: clean files in this target
blink2-clean:
	rm -f debug/blink2.elf
	rm -f debug/blink2.eep
	rm -f debug/blink2.hex
	rm -f debug/src2/*.o
	rm -f debug/src2/*.d

# ==== hello

## hello: initialize for debug build
hello-init:
	mkdir -p debug

debug/hello-dir/src/hello.cpp.o: src/hello.cpp
	c++ -c -std=c++20  "-Isrc"  src/hello.cpp -o debug/hello-dir/src/hello.cpp.o

## hello: build source files
hello-build: debug/hello-dir/src/hello.cpp.o 

debug/hello: debug/hello-dir/src/hello.cpp.o 
	c++ debug/hello-dir/src/hello.cpp.o   -o debug/hello

## hello: link
hello-link: debug/hello hello-build

define fetch_parameter
  $(eval target_name:= $(firstword $(MAKECMDGOALS)))
  $(eval varname := $(target_name)_value)
  $(eval $(varname) := $(wordlist 2,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS)))
  $(eval $($(varname))::;@:)
endef
hello-run: res := $(call fetch_parameter)
## hello: run executable, use "--" if any args use a dash
hello-run: hello-link
	debug/hello $($@_value)

## hello-clean: clean files in this target
hello-clean:
	rm -f debug/hello-dir/src/*.o
	rm -f debug/hello-dir/src/*.d
	rm -f debug/hello

# ==== ut

## ut: initialize for debug build
ut-init:
	mkdir -p debug

debug/ut-dir/ut/mock_arduino/mock_arduino.cpp.o: ut/mock_arduino/mock_arduino.cpp
	g++ -c -g -fdiagnostics-color=always -fprofile-arcs -ftest-coverage -DGTEST_HAS_PTHREAD=1 -std=gnu++20  "-Isrc2"  "-Iut/mock_arduino"  ut/mock_arduino/mock_arduino.cpp -o debug/ut-dir/ut/mock_arduino/mock_arduino.cpp.o
debug/ut-dir/ut/ut_test1.cpp.o: ut/ut_test1.cpp
	g++ -c -g -fdiagnostics-color=always -fprofile-arcs -ftest-coverage -DGTEST_HAS_PTHREAD=1 -std=gnu++20  "-Isrc2"  "-Iut/mock_arduino"  ut/ut_test1.cpp -o debug/ut-dir/ut/ut_test1.cpp.o

## ut: build source files
ut-build: debug/ut-dir/ut/mock_arduino/mock_arduino.cpp.o debug/ut-dir/ut/ut_test1.cpp.o 

debug/ut: debug/ut-dir/ut/mock_arduino/mock_arduino.cpp.o debug/ut-dir/ut/ut_test1.cpp.o 
	g++ debug/ut-dir/ut/mock_arduino/mock_arduino.cpp.o debug/ut-dir/ut/ut_test1.cpp.o  /usr/lib/x86_64-linux-gnu/libgtest.a -lpthread -lgcov -o debug/ut

## ut: link
ut-link: debug/ut ut-build

## ut: show coverage
ut-cov: 
	gcovr --html-details -r debug/ut-dir --sort=uncovered-percent --print-summary -o debug/ut.html --filter src2 

## ut-clean: clean files in this target
ut-clean:
	rm -f debug/ut-dir/ut/mock_arduino/*.o
	rm -f debug/ut-dir/ut/mock_arduino/*.d
	rm -f debug/ut-dir/ut/mock_arduino/*.gcno
	rm -f debug/ut-dir/ut/mock_arduino/*.gcda
	rm -f debug/ut-dir/ut/*.o
	rm -f debug/ut-dir/ut/*.d
	rm -f debug/ut-dir/ut/*.gcno
	rm -f debug/ut-dir/ut/*.gcda
	rm -f debug/ut
	rm -f debug/ut.html
	rm -f debug/ut.css
	rm -f debug/ut.**.html

## clean files
clean: arduino-core-clean blink-clean blink2-clean hello-clean ut-clean 

## this help screen
help:
	@printf "Available targets:\n"
	@awk '/^[a-zA-Z\-\0-9%:\\]+/ { \
          helpMessage = match(lastLine, /^## (.*)/); \
          if (helpMessage) { \
            helpCommand = $$1; \
            helpMessage = substr(lastLine, RSTART + 3, RLENGTH); \
            gsub("\\\\", "", helpCommand); \
            gsub(":+$$", "", helpCommand); \
            printf "  \x1b[32;01m%-35s\x1b[0m %s\n", helpCommand, helpMessage; \
          } \
       } \
       { lastLine = $$0 }' $(MAKEFILE_LIST) | sort -u
	@printf "\n"
