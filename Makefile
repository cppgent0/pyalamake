.PHONY : all clean help  core core-init core-build core-link blink blink-init blink-build blink-link
#-- build all
all:  core core-init core-build core-link blink blink-init blink-build blink-link
#-- build core
core: core-init core-build core-link
#-- build blink
blink: blink-init blink-build blink-link

# ==== core

#-- core: initialize for debug build
core-init:
	@mkdir -p debug
	@mkdir -p debug/core-dir

-include debug/core-dir/CDC.cpp.d
debug/core-dir/CDC.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/CDC.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/CDC.cpp -o debug/core-dir/CDC.cpp.o
-include debug/core-dir/HardwareSerial.cpp.d
debug/core-dir/HardwareSerial.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial.cpp -o debug/core-dir/HardwareSerial.cpp.o
-include debug/core-dir/HardwareSerial0.cpp.d
debug/core-dir/HardwareSerial0.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial0.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial0.cpp -o debug/core-dir/HardwareSerial0.cpp.o
-include debug/core-dir/HardwareSerial1.cpp.d
debug/core-dir/HardwareSerial1.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial1.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial1.cpp -o debug/core-dir/HardwareSerial1.cpp.o
-include debug/core-dir/HardwareSerial2.cpp.d
debug/core-dir/HardwareSerial2.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial2.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial2.cpp -o debug/core-dir/HardwareSerial2.cpp.o
-include debug/core-dir/HardwareSerial3.cpp.d
debug/core-dir/HardwareSerial3.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial3.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial3.cpp -o debug/core-dir/HardwareSerial3.cpp.o
-include debug/core-dir/IPAddress.cpp.d
debug/core-dir/IPAddress.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/IPAddress.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/IPAddress.cpp -o debug/core-dir/IPAddress.cpp.o
-include debug/core-dir/PluggableUSB.cpp.d
debug/core-dir/PluggableUSB.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/PluggableUSB.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/PluggableUSB.cpp -o debug/core-dir/PluggableUSB.cpp.o
-include debug/core-dir/Print.cpp.d
debug/core-dir/Print.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/Print.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/Print.cpp -o debug/core-dir/Print.cpp.o
-include debug/core-dir/Stream.cpp.d
debug/core-dir/Stream.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/Stream.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/Stream.cpp -o debug/core-dir/Stream.cpp.o
-include debug/core-dir/Tone.cpp.d
debug/core-dir/Tone.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/Tone.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/Tone.cpp -o debug/core-dir/Tone.cpp.o
-include debug/core-dir/USBCore.cpp.d
debug/core-dir/USBCore.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/USBCore.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/USBCore.cpp -o debug/core-dir/USBCore.cpp.o
-include debug/core-dir/WMath.cpp.d
debug/core-dir/WMath.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/WMath.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/WMath.cpp -o debug/core-dir/WMath.cpp.o
-include debug/core-dir/WString.cpp.d
debug/core-dir/WString.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/WString.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/WString.cpp -o debug/core-dir/WString.cpp.o
-include debug/core-dir/abi.cpp.d
debug/core-dir/abi.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/abi.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/abi.cpp -o debug/core-dir/abi.cpp.o
-include debug/core-dir/main.cpp.d
debug/core-dir/main.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/main.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/main.cpp -o debug/core-dir/main.cpp.o
-include debug/core-dir/new.cpp.d
debug/core-dir/new.cpp.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/new.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/new.cpp -o debug/core-dir/new.cpp.o

-include debug/core-dir/WInterrupts.c.d
debug/core-dir/WInterrupts.c.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/WInterrupts.c
	avr-gcc -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/WInterrupts.c -o debug/core-dir/WInterrupts.c.o
-include debug/core-dir/hooks.c.d
debug/core-dir/hooks.c.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/hooks.c
	avr-gcc -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/hooks.c -o debug/core-dir/hooks.c.o
-include debug/core-dir/wiring.c.d
debug/core-dir/wiring.c.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring.c
	avr-gcc -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring.c -o debug/core-dir/wiring.c.o
-include debug/core-dir/wiring_analog.c.d
debug/core-dir/wiring_analog.c.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring_analog.c
	avr-gcc -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring_analog.c -o debug/core-dir/wiring_analog.c.o
-include debug/core-dir/wiring_digital.c.d
debug/core-dir/wiring_digital.c.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring_digital.c
	avr-gcc -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring_digital.c -o debug/core-dir/wiring_digital.c.o
-include debug/core-dir/wiring_pulse.c.d
debug/core-dir/wiring_pulse.c.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring_pulse.c
	avr-gcc -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring_pulse.c -o debug/core-dir/wiring_pulse.c.o
-include debug/core-dir/wiring_shift.c.d
debug/core-dir/wiring_shift.c.o: /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring_shift.c
	avr-gcc -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  -g -Os -Wall /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring_shift.c -o debug/core-dir/wiring_shift.c.o

#-- core: compile arduino core source files
core-build:  /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/CDC.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial0.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial1.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial2.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/HardwareSerial3.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/IPAddress.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/PluggableUSB.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/Print.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/Stream.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/Tone.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/USBCore.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/WInterrupts.c /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/WMath.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/WString.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/abi.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/hooks.c /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/main.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/new.cpp /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring.c /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring_analog.c /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring_digital.c /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring_pulse.c /c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino/wiring_shift.c

#-- core: create arduino core library
core-link: debug/core.a

debug/core.a:  debug/core-dir/CDC.cpp.o debug/core-dir/HardwareSerial.cpp.o debug/core-dir/HardwareSerial0.cpp.o debug/core-dir/HardwareSerial1.cpp.o debug/core-dir/HardwareSerial2.cpp.o debug/core-dir/HardwareSerial3.cpp.o debug/core-dir/IPAddress.cpp.o debug/core-dir/PluggableUSB.cpp.o debug/core-dir/Print.cpp.o debug/core-dir/Stream.cpp.o debug/core-dir/Tone.cpp.o debug/core-dir/USBCore.cpp.o debug/core-dir/WMath.cpp.o debug/core-dir/WString.cpp.o debug/core-dir/abi.cpp.o debug/core-dir/main.cpp.o debug/core-dir/new.cpp.o debug/core-dir/WInterrupts.c.o debug/core-dir/hooks.c.o debug/core-dir/wiring.c.o debug/core-dir/wiring_analog.c.o debug/core-dir/wiring_digital.c.o debug/core-dir/wiring_pulse.c.o debug/core-dir/wiring_shift.c.o
	rm -f debug/core.a
	avr-ar rcs debug/core.a debug/core-dir/CDC.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/HardwareSerial.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/HardwareSerial0.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/HardwareSerial1.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/HardwareSerial2.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/HardwareSerial3.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/IPAddress.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/PluggableUSB.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/Print.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/Stream.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/Tone.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/USBCore.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/WInterrupts.c.o
	avr-ar rcs debug/core.a debug/core-dir/WMath.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/WString.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/abi.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/hooks.c.o
	avr-ar rcs debug/core.a debug/core-dir/main.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/new.cpp.o
	avr-ar rcs debug/core.a debug/core-dir/wiring.c.o
	avr-ar rcs debug/core.a debug/core-dir/wiring_analog.c.o
	avr-ar rcs debug/core.a debug/core-dir/wiring_digital.c.o
	avr-ar rcs debug/core.a debug/core-dir/wiring_pulse.c.o
	avr-ar rcs debug/core.a debug/core-dir/wiring_shift.c.o

#-- core: clean files in this target
core-clean:
	rm -f debug/core.a
	rm -f debug/core-dir/*.o
	rm -f debug/core-dir/*.d

# ==== blink

#-- blink: initialize for debug build
blink-init:
	@mkdir -p debug
	@mkdir -p debug/blink-dir/src
	@mkdir -p debug/blink-dir/c/Users/micro/Arduino/libraries/Servo/src/avr

-include debug/blink-dir/src/blink.cpp.d
debug/blink-dir/src/blink.cpp.o: src/blink.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11 -g -Os -Wall -DARDUINO_ARCH_AVR "-Isrc" "-I/c/Users/micro/Arduino/libraries/Servo/src"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  src/blink.cpp -o debug/blink-dir/src/blink.cpp.o
-include debug/blink-dir/src/common.cpp.d
debug/blink-dir/src/common.cpp.o: src/common.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11 -g -Os -Wall -DARDUINO_ARCH_AVR "-Isrc" "-I/c/Users/micro/Arduino/libraries/Servo/src"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  src/common.cpp -o debug/blink-dir/src/common.cpp.o
-include debug/blink-dir/c/Users/micro/Arduino/libraries/Servo/src/avr/Servo.cpp.d
debug/blink-dir/c/Users/micro/Arduino/libraries/Servo/src/avr/Servo.cpp.o: /c/Users/micro/Arduino/libraries/Servo/src/avr/Servo.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11 -g -Os -Wall -DARDUINO_ARCH_AVR "-Isrc" "-I/c/Users/micro/Arduino/libraries/Servo/src"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/cores/arduino"  "-I/c/Users/micro/AppData/Local/Arduino15/packages/arduino/hardware/avr/1.8.6/variants/standard"  /c/Users/micro/Arduino/libraries/Servo/src/avr/Servo.cpp -o debug/blink-dir/c/Users/micro/Arduino/libraries/Servo/src/avr/Servo.cpp.o

#-- blink: build sketch
blink-build: src/blink.cpp src/common.cpp /c/Users/micro/Arduino/libraries/Servo/src/avr/Servo.cpp 

#-- blink: link sketch and core
blink-link: core debug/blink.hex

debug/blink.elf: debug/blink-dir/src/blink.cpp.o debug/blink-dir/src/common.cpp.o debug/blink-dir/c/Users/micro/Arduino/libraries/Servo/src/avr/Servo.cpp.o  debug/core.a
	avr-gcc -Os -Wl,--gc-sections -mmcu=atmega328p -o debug/blink.elf debug/blink-dir/src/blink.cpp.o debug/blink-dir/src/common.cpp.o debug/blink-dir/c/Users/micro/Arduino/libraries/Servo/src/avr/Servo.cpp.o  debug/core.a -lm

debug/blink.eep: debug/blink.elf
	avr-objcopy -O ihex -j .eeprom --set-section-flags=.eeprom=alloc,load --no-change-warnings --change-section-lma .eeprom=0 debug/blink.elf debug/blink.eep

debug/blink.hex: debug/blink.elf debug/blink.eep
	avr-objcopy -O ihex -R .eeprom debug/blink.elf debug/blink.hex

#-- blink: upload to arduino
blink-upload: blink-link
	avrdude -v -C/c/Users/micro/AppData/Local/Arduino15/packages/arduino/tools/avrdude/6.3.0-arduino17/etc/avrdude.conf -patmega328p -carduino -PCOM3 -b57600 -D -Uflash:w:debug/blink.hex:i -Ueeprom:w:debug/blink.eep:i

#-- blink: clean files in this target
blink-clean:
	rm -f debug/blink.elf
	rm -f debug/blink.eep
	rm -f debug/blink.hex
	rm -f debug/blink-dir/src/*.o
	rm -f debug/blink-dir/src/*.d
	rm -f debug/blink-dir/c/Users/micro/Arduino/libraries/Servo/src/avr/*.o
	rm -f debug/blink-dir/c/Users/micro/Arduino/libraries/Servo/src/avr/*.d

#-- clean files
clean: core-clean blink-clean 

help:
	@printf "Available targets:\n"
	@printf "  [32;01mall                                [0m build all\n"
	@printf "  [32;01mblink                              [0m build blink\n"
	@printf "    [32;01mblink-build                        [0m blink: build sketch\n"
	@printf "    [32;01mblink-clean                        [0m blink: clean files in this target\n"
	@printf "    [32;01mblink-init                         [0m blink: initialize for debug build\n"
	@printf "    [32;01mblink-link                         [0m blink: link sketch and core\n"
	@printf "    [32;01mblink-upload                       [0m blink: upload to arduino\n"
	@printf "  [32;01mclean                              [0m clean files\n"
	@printf "  [32;01mcore                               [0m build core\n"
	@printf "    [32;01mcore-build                         [0m core: compile arduino core source files\n"
	@printf "    [32;01mcore-clean                         [0m core: clean files in this target\n"
	@printf "    [32;01mcore-init                          [0m core: initialize for debug build\n"
	@printf "    [32;01mcore-link                          [0m core: create arduino core library\n"
	@printf "  [32;01mhelp                               [0m this help info\n"
	@printf "\n"
