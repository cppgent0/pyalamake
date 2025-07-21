.PHONY : all clean help  core core-init core-build core-link blink blink-init blink-build blink-link blink2 blink2-init blink2-build blink2-link ut ut-init ut-build ut-link hello_c hello_c-init hello_c-build hello_c-link c_static c_static-init c_static-build c_static-shared test_c_static test_c_static-init test_c_static-build test_c_static-link c_shared c_shared-init c_shared-build c_shared-shared test_c_shared test_c_shared-init test_c_shared-build test_c_shared-link hello hello-init hello-build hello-link cpiptest cpiptest-init cpiptest-build cpiptest-link log_static log_static-init log_static-build log_static-shared log_test_static log_test_static-init log_test_static-build log_test_static-link log_shared log_shared-init log_shared-build log_shared-shared log_test_shared log_test_shared-init log_test_shared-build log_test_shared-link py_example py_example-init py_example-gen swig_py_test swig_py_test-init swig_py_test-build swig_py_test-shared rb_example rb_example-init rb_example-gen swig_rb_test swig_rb_test-init swig_rb_test-build swig_rb_test-shared js_example js_example-init js_example-gen man1 
#-- build all
all:  core core-init core-build core-link blink blink-init blink-build blink-link blink2 blink2-init blink2-build blink2-link ut ut-init ut-build ut-link hello_c hello_c-init hello_c-build hello_c-link c_static c_static-init c_static-build c_static-shared test_c_static test_c_static-init test_c_static-build test_c_static-link c_shared c_shared-init c_shared-build c_shared-shared test_c_shared test_c_shared-init test_c_shared-build test_c_shared-link hello hello-init hello-build hello-link cpiptest cpiptest-init cpiptest-build cpiptest-link log_static log_static-init log_static-build log_static-shared log_test_static log_test_static-init log_test_static-build log_test_static-link log_shared log_shared-init log_shared-build log_shared-shared log_test_shared log_test_shared-init log_test_shared-build log_test_shared-link py_example py_example-init py_example-gen swig_py_test swig_py_test-init swig_py_test-build swig_py_test-shared rb_example rb_example-init rb_example-gen swig_rb_test swig_rb_test-init swig_rb_test-build swig_rb_test-shared js_example js_example-init js_example-gen man1 
#-- build core
core: core-init core-build core-link
#-- build blink
blink: blink-init blink-build blink-link
#-- build blink2
blink2: blink2-init blink2-build blink2-link
#-- build ut
ut: ut-init ut-build ut-link
#-- build hello_c
hello_c: hello_c-init hello_c-build hello_c-link
#-- build c_static
c_static: c_static-init c_static-build c_static-shared
#-- build test_c_static
test_c_static: test_c_static-init test_c_static-build test_c_static-link
#-- build c_shared
c_shared: c_shared-init c_shared-build c_shared-shared
#-- build test_c_shared
test_c_shared: test_c_shared-init test_c_shared-build test_c_shared-link
#-- build hello
hello: hello-init hello-build hello-link
#-- build cpiptest
cpiptest: cpiptest-init cpiptest-build cpiptest-link
#-- build log_static
log_static: log_static-init log_static-build log_static-shared
#-- build log_test_static
log_test_static: log_test_static-init log_test_static-build log_test_static-link
#-- build log_shared
log_shared: log_shared-init log_shared-build log_shared-shared
#-- build log_test_shared
log_test_shared: log_test_shared-init log_test_shared-build log_test_shared-link
#-- build py_example
py_example: py_example-init py_example-gen
#-- build swig_py_test
swig_py_test: swig_py_test-init swig_py_test-build swig_py_test-shared
#-- build rb_example
rb_example: rb_example-init rb_example-gen
#-- build swig_rb_test
swig_rb_test: swig_rb_test-init swig_rb_test-build swig_rb_test-shared
#-- build js_example
js_example: js_example-init js_example-gen
#-- build man1
man1:

# ==== core

#-- core: initialize for debug build
core-init:
	@mkdir -p debug
	@mkdir -p debug/core-dir

-include debug/core-dir/CDC.cpp.d
debug/core-dir/CDC.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/CDC.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/CDC.cpp -o debug/core-dir/CDC.cpp.o
-include debug/core-dir/HardwareSerial.cpp.d
debug/core-dir/HardwareSerial.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial.cpp -o debug/core-dir/HardwareSerial.cpp.o
-include debug/core-dir/HardwareSerial0.cpp.d
debug/core-dir/HardwareSerial0.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial0.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial0.cpp -o debug/core-dir/HardwareSerial0.cpp.o
-include debug/core-dir/HardwareSerial1.cpp.d
debug/core-dir/HardwareSerial1.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial1.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial1.cpp -o debug/core-dir/HardwareSerial1.cpp.o
-include debug/core-dir/HardwareSerial2.cpp.d
debug/core-dir/HardwareSerial2.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial2.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial2.cpp -o debug/core-dir/HardwareSerial2.cpp.o
-include debug/core-dir/HardwareSerial3.cpp.d
debug/core-dir/HardwareSerial3.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial3.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial3.cpp -o debug/core-dir/HardwareSerial3.cpp.o
-include debug/core-dir/IPAddress.cpp.d
debug/core-dir/IPAddress.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/IPAddress.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/IPAddress.cpp -o debug/core-dir/IPAddress.cpp.o
-include debug/core-dir/PluggableUSB.cpp.d
debug/core-dir/PluggableUSB.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/PluggableUSB.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/PluggableUSB.cpp -o debug/core-dir/PluggableUSB.cpp.o
-include debug/core-dir/Print.cpp.d
debug/core-dir/Print.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/Print.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/Print.cpp -o debug/core-dir/Print.cpp.o
-include debug/core-dir/Stream.cpp.d
debug/core-dir/Stream.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/Stream.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/Stream.cpp -o debug/core-dir/Stream.cpp.o
-include debug/core-dir/Tone.cpp.d
debug/core-dir/Tone.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/Tone.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/Tone.cpp -o debug/core-dir/Tone.cpp.o
-include debug/core-dir/USBCore.cpp.d
debug/core-dir/USBCore.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/USBCore.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/USBCore.cpp -o debug/core-dir/USBCore.cpp.o
-include debug/core-dir/WMath.cpp.d
debug/core-dir/WMath.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/WMath.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/WMath.cpp -o debug/core-dir/WMath.cpp.o
-include debug/core-dir/WString.cpp.d
debug/core-dir/WString.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/WString.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/WString.cpp -o debug/core-dir/WString.cpp.o
-include debug/core-dir/abi.cpp.d
debug/core-dir/abi.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/abi.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/abi.cpp -o debug/core-dir/abi.cpp.o
-include debug/core-dir/main.cpp.d
debug/core-dir/main.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/main.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/main.cpp -o debug/core-dir/main.cpp.o
-include debug/core-dir/new.cpp.d
debug/core-dir/new.cpp.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/new.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/new.cpp -o debug/core-dir/new.cpp.o

-include debug/core-dir/WInterrupts.c.d
debug/core-dir/WInterrupts.c.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/WInterrupts.c
	avr-gcc -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/WInterrupts.c -o debug/core-dir/WInterrupts.c.o
-include debug/core-dir/hooks.c.d
debug/core-dir/hooks.c.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/hooks.c
	avr-gcc -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/hooks.c -o debug/core-dir/hooks.c.o
-include debug/core-dir/wiring.c.d
debug/core-dir/wiring.c.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring.c
	avr-gcc -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring.c -o debug/core-dir/wiring.c.o
-include debug/core-dir/wiring_analog.c.d
debug/core-dir/wiring_analog.c.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_analog.c
	avr-gcc -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_analog.c -o debug/core-dir/wiring_analog.c.o
-include debug/core-dir/wiring_digital.c.d
debug/core-dir/wiring_digital.c.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_digital.c
	avr-gcc -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_digital.c -o debug/core-dir/wiring_digital.c.o
-include debug/core-dir/wiring_pulse.c.d
debug/core-dir/wiring_pulse.c.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_pulse.c
	avr-gcc -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_pulse.c -o debug/core-dir/wiring_pulse.c.o
-include debug/core-dir/wiring_shift.c.d
debug/core-dir/wiring_shift.c.o: /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_shift.c
	avr-gcc -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  -g -Os -Wall  /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_shift.c -o debug/core-dir/wiring_shift.c.o

#-- core: compile arduino core source files
core-build:  /usr/share/arduino/hardware/arduino/avr/cores/arduino/CDC.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial0.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial1.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial2.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/HardwareSerial3.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/IPAddress.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/PluggableUSB.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/Print.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/Stream.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/Tone.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/USBCore.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/WInterrupts.c /usr/share/arduino/hardware/arduino/avr/cores/arduino/WMath.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/WString.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/abi.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/hooks.c /usr/share/arduino/hardware/arduino/avr/cores/arduino/main.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/new.cpp /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring.c /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_analog.c /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_digital.c /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_pulse.c /usr/share/arduino/hardware/arduino/avr/cores/arduino/wiring_shift.c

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
	@rm -f debug/core.a
	@rm -f debug/core-dir/*.o
	@rm -f debug/core-dir/*.d

# ==== blink

#-- blink: initialize for debug build
blink-init:
	@mkdir -p debug
	@mkdir -p debug/blink-dir/src1
	@mkdir -p debug/blink-dir/home/arrizza/Arduino/libraries/Servo/src/avr

-include debug/blink-dir/src1/blink.cpp.d
debug/blink-dir/src1/blink.cpp.o: src1/blink.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11 -g -Os -Wall -DARDUINO_ARCH_AVR  "-Isrc1" "-I/home/arrizza/Arduino/libraries/Servo/src"  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  src1/blink.cpp -o debug/blink-dir/src1/blink.cpp.o
-include debug/blink-dir/src1/common.cpp.d
debug/blink-dir/src1/common.cpp.o: src1/common.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11 -g -Os -Wall -DARDUINO_ARCH_AVR  "-Isrc1" "-I/home/arrizza/Arduino/libraries/Servo/src"  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  src1/common.cpp -o debug/blink-dir/src1/common.cpp.o
-include debug/blink-dir/home/arrizza/Arduino/libraries/Servo/src/avr/Servo.cpp.d
debug/blink-dir/home/arrizza/Arduino/libraries/Servo/src/avr/Servo.cpp.o: /home/arrizza/Arduino/libraries/Servo/src/avr/Servo.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11 -g -Os -Wall -DARDUINO_ARCH_AVR  "-Isrc1" "-I/home/arrizza/Arduino/libraries/Servo/src"  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  /home/arrizza/Arduino/libraries/Servo/src/avr/Servo.cpp -o debug/blink-dir/home/arrizza/Arduino/libraries/Servo/src/avr/Servo.cpp.o

#-- blink: build sketch
blink-build: src1/blink.cpp src1/common.cpp /home/arrizza/Arduino/libraries/Servo/src/avr/Servo.cpp 

#-- blink: link sketch and core
blink-link: core debug/blink.hex

debug/blink.elf: debug/blink-dir/src1/blink.cpp.o debug/blink-dir/src1/common.cpp.o debug/blink-dir/home/arrizza/Arduino/libraries/Servo/src/avr/Servo.cpp.o  debug/core.a
	avr-gcc -Os -Wl,--gc-sections -mmcu=atmega328p -o debug/blink.elf debug/blink-dir/src1/blink.cpp.o debug/blink-dir/src1/common.cpp.o debug/blink-dir/home/arrizza/Arduino/libraries/Servo/src/avr/Servo.cpp.o  debug/core.a -lm

debug/blink.eep: debug/blink.elf
	avr-objcopy -O ihex -j .eeprom --set-section-flags=.eeprom=alloc,load --no-change-warnings --change-section-lma .eeprom=0 debug/blink.elf debug/blink.eep

debug/blink.hex: debug/blink.elf debug/blink.eep
	avr-objcopy -O ihex -R .eeprom debug/blink.elf debug/blink.hex

#-- blink: upload to arduino
blink-upload: blink-link
	avrdude -v -C/usr/share/arduino/hardware/tools/avrdude.conf -patmega328p -carduino -P/dev/ttyUSB0 -b57600 -D -Uflash:w:debug/blink.hex:i -Ueeprom:w:debug/blink.eep:i

#-- blink: clean files in this target
blink-clean:
	@rm -f debug/blink.elf
	@rm -f debug/blink.eep
	@rm -f debug/blink.hex
	@rm -f debug/blink-dir/src1/*.o
	@rm -f debug/blink-dir/src1/*.d
	@rm -f debug/blink-dir/home/arrizza/Arduino/libraries/Servo/src/avr/*.o
	@rm -f debug/blink-dir/home/arrizza/Arduino/libraries/Servo/src/avr/*.d

# ==== blink2

#-- blink2: initialize for debug build
blink2-init:
	@mkdir -p debug
	@mkdir -p debug/blink2-dir/src2

-include debug/blink2-dir/src2/blink.cpp.d
debug/blink2-dir/src2/blink.cpp.o: src2/blink.cpp
	avr-g++ -MMD -c -ffunction-sections -fdata-sections -mmcu=atmega328p -DF_CPU=16000000L -DUSB_VID=null -DUSB_PID=null -DARDUINO=106 -fno-exceptions -fno-threadsafe-statics -std=c++11 -g -Os -Wall  "-Isrc2"  "-I/usr/share/arduino/hardware/arduino/avr/cores/arduino"  "-I/usr/share/arduino/hardware/arduino/avr/variants/standard"  src2/blink.cpp -o debug/blink2-dir/src2/blink.cpp.o

#-- blink2: build sketch
blink2-build: src2/blink.cpp 

#-- blink2: link sketch and core
blink2-link: core debug/blink2.hex

debug/blink2.elf: debug/blink2-dir/src2/blink.cpp.o  debug/core.a
	avr-gcc -Os -Wl,--gc-sections -mmcu=atmega328p -o debug/blink2.elf debug/blink2-dir/src2/blink.cpp.o  debug/core.a -lm

debug/blink2.eep: debug/blink2.elf
	avr-objcopy -O ihex -j .eeprom --set-section-flags=.eeprom=alloc,load --no-change-warnings --change-section-lma .eeprom=0 debug/blink2.elf debug/blink2.eep

debug/blink2.hex: debug/blink2.elf debug/blink2.eep
	avr-objcopy -O ihex -R .eeprom debug/blink2.elf debug/blink2.hex

#-- blink2: upload to arduino
blink2-upload: blink2-link
	avrdude -v -C/usr/share/arduino/hardware/tools/avrdude.conf -patmega328p -carduino -P/dev/ttyUSB0 -b57600 -D -Uflash:w:debug/blink2.hex:i -Ueeprom:w:debug/blink2.eep:i

#-- blink2: clean files in this target
blink2-clean:
	@rm -f debug/blink2.elf
	@rm -f debug/blink2.eep
	@rm -f debug/blink2.hex
	@rm -f debug/blink2-dir/src2/*.o
	@rm -f debug/blink2-dir/src2/*.d

# ==== ut

#-- ut: initialize for debug build
ut-init:
	@mkdir -p debug
	@mkdir -p debug/ut-dir/ut/mock_arduino
	@mkdir -p debug/ut-dir/ut

-include debug/ut-dir/ut/mock_arduino/mock_arduino.cpp.d
debug/ut-dir/ut/mock_arduino/mock_arduino.cpp.o: ut/mock_arduino/mock_arduino.cpp
	g++ -MMD -c "-Isrc2" "-Iut/mock_arduino"  -g -fdiagnostics-color=always -fprofile-arcs -ftest-coverage -DGTEST_HAS_PTHREAD=1 -std=gnu++20 -D_UCRT -D_GNU_SOURCE  ut/mock_arduino/mock_arduino.cpp -o debug/ut-dir/ut/mock_arduino/mock_arduino.cpp.o
-include debug/ut-dir/ut/ut_test1.cpp.d
debug/ut-dir/ut/ut_test1.cpp.o: ut/ut_test1.cpp
	g++ -MMD -c "-Isrc2" "-Iut/mock_arduino"  -g -fdiagnostics-color=always -fprofile-arcs -ftest-coverage -DGTEST_HAS_PTHREAD=1 -std=gnu++20 -D_UCRT -D_GNU_SOURCE  ut/ut_test1.cpp -o debug/ut-dir/ut/ut_test1.cpp.o

#-- ut: build source files
ut-build: debug/ut-dir/ut/mock_arduino/mock_arduino.cpp.o debug/ut-dir/ut/ut_test1.cpp.o 

debug/ut: debug/ut-dir/ut/mock_arduino/mock_arduino.cpp.o debug/ut-dir/ut/ut_test1.cpp.o 
	g++ debug/ut-dir/ut/mock_arduino/mock_arduino.cpp.o debug/ut-dir/ut/ut_test1.cpp.o    -lgtest -lpthread -lgcov -lgtest_main  -o debug/ut

#-- ut: link
ut-link: debug/ut ut-build

#-- ut: show coverage
ut-cov:
	gcovr --html-details --sort=uncovered-percent --print-summary -o debug/ut.html --filter src2 
	@echo "see debug/ut.html" for HTML report

# used to pass args in cpp and gtest cmd lines
%:
	@:
#-- ut: run executable
ut-run: ut-link
	debug/ut $(filter-out $@,$(MAKECMDGOALS))

#-- ut: reset coverage info
ut-cov-reset:
	rm -f debug/ut-dir/ut/mock_arduino/*.gcda
	rm -f debug/ut-dir/ut/*.gcda

#-- ut: clean files in this target
ut-clean: ut-cov-reset
	@rm -f debug/ut-dir/ut/mock_arduino/*.o
	@rm -f debug/ut-dir/ut/mock_arduino/*.d
	@rm -f debug/ut-dir/ut/mock_arduino/*.gcno
	@rm -f debug/ut-dir/ut/*.o
	@rm -f debug/ut-dir/ut/*.d
	@rm -f debug/ut-dir/ut/*.gcno
	@rm -f debug/ut
	@rm -f debug/ut.html
	@rm -f debug/ut.css
	@rm -f debug/ut.**.html

# ==== hello_c

#-- hello_c: initialize for debug build
hello_c-init:
	@mkdir -p debug
	@mkdir -p debug/hello_c-dir/src6

-include debug/hello_c-dir/src6/hello.c.d
debug/hello_c-dir/src6/hello.c.o: src6/hello.c
	gcc -MMD -c "-Isrc6" "-Isrc1"  -D_GNU_SOURCE -std=c17  src6/hello.c -o debug/hello_c-dir/src6/hello.c.o

#-- hello_c: build source files
hello_c-build: debug/hello_c-dir/src6/hello.c.o 

debug/hello_c: debug/hello_c-dir/src6/hello.c.o 
	gcc debug/hello_c-dir/src6/hello.c.o     -o debug/hello_c

#-- hello_c: link
hello_c-link: debug/hello_c

#-- hello_c: run executable
hello_c-run: hello_c-link
	@debug/hello_c $(filter-out $@,$(MAKECMDGOALS))

#-- hello_c: clean files in this target
hello_c-clean:
	@rm -f debug/hello_c-dir/src6/*.o
	@rm -f debug/hello_c-dir/src6/*.d
	@rm -f debug/hello_c

# ==== c_static

#-- c_static: initialize for debug build
c_static-init:
	@mkdir -p debug
	@mkdir -p debug/c_static-dir/src6

-include debug/c_static-dir/src6/common.c.d
debug/c_static-dir/src6/common.c.o: src6/common.c
	gcc -MMD  -c "-Isrc6"  -D_GNU_SOURCE -std=c17  src6/common.c -o debug/c_static-dir/src6/common.c.o

#-- c_static: build source files
c_static-build: debug/c_static-dir/src6/common.c.o 

debug/libc_static.a: debug/c_static-dir/src6/common.c.o 
	ar rcs debug/libc_static.a debug/c_static-dir/src6/common.c.o    

#-- c_static: link
c_static-shared: debug/libc_static.a

#-- c_static: clean files in this target
c_static-clean:
	@rm -f debug/c_static-dir/src6/*.o
	@rm -f debug/c_static-dir/src6/*.d
	@rm -f debug/libc_static.a

# ==== test_c_static

#-- test_c_static: initialize for debug build
test_c_static-init:
	@mkdir -p debug
	@mkdir -p debug/test_c_static-dir/src6

-include debug/test_c_static-dir/src6/test_common.c.d
debug/test_c_static-dir/src6/test_common.c.o: src6/test_common.c
	gcc -MMD -c "-Isrc6"  -D_GNU_SOURCE -std=c17  src6/test_common.c -o debug/test_c_static-dir/src6/test_common.c.o

#-- test_c_static: build source files
test_c_static-build: debug/test_c_static-dir/src6/test_common.c.o 

debug/test_c_static: debug/test_c_static-dir/src6/test_common.c.o 
	gcc debug/test_c_static-dir/src6/test_common.c.o   -Ldebug  -lc_static  -o debug/test_c_static

#-- test_c_static: link
test_c_static-link: debug/test_c_static

#-- test_c_static: run executable
test_c_static-run: test_c_static-link
	@debug/test_c_static $(filter-out $@,$(MAKECMDGOALS))

#-- test_c_static: clean files in this target
test_c_static-clean:
	@rm -f debug/test_c_static-dir/src6/*.o
	@rm -f debug/test_c_static-dir/src6/*.d
	@rm -f debug/test_c_static

# ==== c_shared

#-- c_shared: initialize for debug build
c_shared-init:
	@mkdir -p debug
	@mkdir -p debug/c_shared-dir/src6

-include debug/c_shared-dir/src6/common.c.d
debug/c_shared-dir/src6/common.c.o: src6/common.c
	gcc -MMD -fPIC  -c  -D_GNU_SOURCE -std=c17  src6/common.c -o debug/c_shared-dir/src6/common.c.o

#-- c_shared: build source files
c_shared-build: debug/c_shared-dir/src6/common.c.o 

debug/libc_shared.so: debug/c_shared-dir/src6/common.c.o 
	gcc -MMD --shared -fPIC debug/c_shared-dir/src6/common.c.o     -o debug/libc_shared.so

#-- c_shared: link
c_shared-shared: debug/libc_shared.so

#-- c_shared: clean files in this target
c_shared-clean:
	@rm -f debug/c_shared-dir/src6/*.o
	@rm -f debug/c_shared-dir/src6/*.d
	@rm -f debug/libc_shared.so

# ==== test_c_shared

#-- test_c_shared: initialize for debug build
test_c_shared-init:
	@mkdir -p debug
	@mkdir -p debug/test_c_shared-dir/src6

-include debug/test_c_shared-dir/src6/test_common.c.d
debug/test_c_shared-dir/src6/test_common.c.o: src6/test_common.c
	gcc -MMD -c "-Isrc6"  -D_GNU_SOURCE -std=c17  src6/test_common.c -o debug/test_c_shared-dir/src6/test_common.c.o

#-- test_c_shared: build source files
test_c_shared-build: debug/test_c_shared-dir/src6/test_common.c.o 

debug/test_c_shared: debug/test_c_shared-dir/src6/test_common.c.o 
	gcc debug/test_c_shared-dir/src6/test_common.c.o   -Ldebug  -lc_shared  -o debug/test_c_shared

#-- test_c_shared: link
test_c_shared-link: debug/test_c_shared

#-- test_c_shared: run executable
test_c_shared-run: test_c_shared-link
	@debug/test_c_shared $(filter-out $@,$(MAKECMDGOALS))

#-- test_c_shared: clean files in this target
test_c_shared-clean:
	@rm -f debug/test_c_shared-dir/src6/*.o
	@rm -f debug/test_c_shared-dir/src6/*.d
	@rm -f debug/test_c_shared

# ==== hello

#-- hello: initialize for debug build
hello-init:
	@mkdir -p debug
	@mkdir -p debug/hello-dir/src1

-include debug/hello-dir/src1/hello.cpp.d
debug/hello-dir/src1/hello.cpp.o: src1/hello.cpp
	g++ -MMD -c "-Isrc1"  -D_GNU_SOURCE -std=c++20  src1/hello.cpp -o debug/hello-dir/src1/hello.cpp.o

#-- hello: build source files
hello-build: debug/hello-dir/src1/hello.cpp.o 

debug/hello: debug/hello-dir/src1/hello.cpp.o 
	g++ debug/hello-dir/src1/hello.cpp.o     -o debug/hello

#-- hello: link
hello-link: debug/hello

#-- hello: run executable
hello-run: hello-link
	@debug/hello $(filter-out $@,$(MAKECMDGOALS))

#-- hello: clean files in this target
hello-clean:
	@rm -f debug/hello-dir/src1/*.o
	@rm -f debug/hello-dir/src1/*.d
	@rm -f debug/hello

# ==== cpiptest

#-- cpiptest: initialize for debug build
cpiptest-init:
	@mkdir -p debug
	@mkdir -p debug/cpiptest-dir/src3
	@mkdir -p debug/cpiptest-dir/home/arrizza/projects/cpip/cpip/logger

-include debug/cpiptest-dir/src3/main.cpp.d
debug/cpiptest-dir/src3/main.cpp.o: src3/main.cpp
	g++ -MMD -c "-Isrc3" "-I/home/arrizza/projects/cpip"  -D_GNU_SOURCE -std=c++20  src3/main.cpp -o debug/cpiptest-dir/src3/main.cpp.o
-include debug/cpiptest-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.d
debug/cpiptest-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o: /home/arrizza/projects/cpip/cpip/logger/logger.cpp
	g++ -MMD -c "-Isrc3" "-I/home/arrizza/projects/cpip"  -D_GNU_SOURCE -std=c++20  /home/arrizza/projects/cpip/cpip/logger/logger.cpp -o debug/cpiptest-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o

#-- cpiptest: build source files
cpiptest-build: debug/cpiptest-dir/src3/main.cpp.o debug/cpiptest-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o 

debug/cpiptest: debug/cpiptest-dir/src3/main.cpp.o debug/cpiptest-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o 
	g++ debug/cpiptest-dir/src3/main.cpp.o debug/cpiptest-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o     -o debug/cpiptest

#-- cpiptest: link
cpiptest-link: debug/cpiptest

#-- cpiptest: run executable
cpiptest-run: cpiptest-link
	@debug/cpiptest $(filter-out $@,$(MAKECMDGOALS))

#-- cpiptest: clean files in this target
cpiptest-clean:
	@rm -f debug/cpiptest-dir/src3/*.o
	@rm -f debug/cpiptest-dir/src3/*.d
	@rm -f debug/cpiptest-dir/home/arrizza/projects/cpip/cpip/logger/*.o
	@rm -f debug/cpiptest-dir/home/arrizza/projects/cpip/cpip/logger/*.d
	@rm -f debug/cpiptest

# ==== log_static

#-- log_static: initialize for debug build
log_static-init:
	@mkdir -p debug
	@mkdir -p debug/log_static-dir/home/arrizza/projects/cpip/cpip/logger

-include debug/log_static-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.d
debug/log_static-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o: /home/arrizza/projects/cpip/cpip/logger/logger.cpp
	g++ -MMD  -c "-I/home/arrizza/projects/cpip"  -D_GNU_SOURCE -std=c++20  /home/arrizza/projects/cpip/cpip/logger/logger.cpp -o debug/log_static-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o

#-- log_static: build source files
log_static-build: debug/log_static-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o 

debug/liblog_static.a: debug/log_static-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o 
	ar rcs debug/liblog_static.a debug/log_static-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o    

#-- log_static: link
log_static-shared: debug/liblog_static.a

#-- log_static: clean files in this target
log_static-clean:
	@rm -f debug/log_static-dir/home/arrizza/projects/cpip/cpip/logger/*.o
	@rm -f debug/log_static-dir/home/arrizza/projects/cpip/cpip/logger/*.d
	@rm -f debug/liblog_static.a

# ==== log_test_static

#-- log_test_static: initialize for debug build
log_test_static-init:
	@mkdir -p debug
	@mkdir -p debug/log_test_static-dir/src4

-include debug/log_test_static-dir/src4/main.cpp.d
debug/log_test_static-dir/src4/main.cpp.o: src4/main.cpp
	g++ -MMD -c "-Isrc4" "-I/home/arrizza/projects/cpip"  -D_GNU_SOURCE -std=c++20  src4/main.cpp -o debug/log_test_static-dir/src4/main.cpp.o

#-- log_test_static: build source files
log_test_static-build: debug/log_test_static-dir/src4/main.cpp.o 

debug/log_test_static: debug/log_test_static-dir/src4/main.cpp.o 
	g++ debug/log_test_static-dir/src4/main.cpp.o   -Ldebug  -llog_static  -o debug/log_test_static

#-- log_test_static: link
log_test_static-link: debug/log_test_static

#-- log_test_static: run executable
log_test_static-run: log_test_static-link
	@debug/log_test_static $(filter-out $@,$(MAKECMDGOALS))

#-- log_test_static: clean files in this target
log_test_static-clean:
	@rm -f debug/log_test_static-dir/src4/*.o
	@rm -f debug/log_test_static-dir/src4/*.d
	@rm -f debug/log_test_static

# ==== log_shared

#-- log_shared: initialize for debug build
log_shared-init:
	@mkdir -p debug
	@mkdir -p debug/log_shared-dir/home/arrizza/projects/cpip/cpip/logger

-include debug/log_shared-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.d
debug/log_shared-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o: /home/arrizza/projects/cpip/cpip/logger/logger.cpp
	g++ -MMD -fPIC  -c "-I/home/arrizza/projects/cpip"  -D_GNU_SOURCE -std=c++20  /home/arrizza/projects/cpip/cpip/logger/logger.cpp -o debug/log_shared-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o

#-- log_shared: build source files
log_shared-build: debug/log_shared-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o 

debug/liblog_shared.so: debug/log_shared-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o 
	g++ -MMD --shared -fPIC debug/log_shared-dir/home/arrizza/projects/cpip/cpip/logger/logger.cpp.o     -o debug/liblog_shared.so

#-- log_shared: link
log_shared-shared: debug/liblog_shared.so

#-- log_shared: clean files in this target
log_shared-clean:
	@rm -f debug/log_shared-dir/home/arrizza/projects/cpip/cpip/logger/*.o
	@rm -f debug/log_shared-dir/home/arrizza/projects/cpip/cpip/logger/*.d
	@rm -f debug/liblog_shared.so

# ==== log_test_shared

#-- log_test_shared: initialize for debug build
log_test_shared-init:
	@mkdir -p debug
	@mkdir -p debug/log_test_shared-dir/src4

-include debug/log_test_shared-dir/src4/main.cpp.d
debug/log_test_shared-dir/src4/main.cpp.o: src4/main.cpp
	g++ -MMD -c "-Isrc4" "-I/home/arrizza/projects/cpip"  -D_GNU_SOURCE -std=c++20  src4/main.cpp -o debug/log_test_shared-dir/src4/main.cpp.o

#-- log_test_shared: build source files
log_test_shared-build: debug/log_test_shared-dir/src4/main.cpp.o 

debug/log_test_shared: debug/log_test_shared-dir/src4/main.cpp.o 
	g++ debug/log_test_shared-dir/src4/main.cpp.o   -Ldebug  -llog_shared  -o debug/log_test_shared

#-- log_test_shared: link
log_test_shared-link: debug/log_test_shared

#-- log_test_shared: run executable
log_test_shared-run: log_test_shared-link
	@debug/log_test_shared $(filter-out $@,$(MAKECMDGOALS))

#-- log_test_shared: clean files in this target
log_test_shared-clean:
	@rm -f debug/log_test_shared-dir/src4/*.o
	@rm -f debug/log_test_shared-dir/src4/*.d
	@rm -f debug/log_test_shared

# ==== py_example

#-- py_example: initialize for debug build
py_example-init:
	@mkdir -p debug
	@mkdir -p debug/py_example-dir/src5

debug/py_example-dir/src5/example.i.cpp: src5/example.i
	swig -python -c++  -o debug/py_example-dir/src5/example.i.cpp src5/example.i 

#-- py_example: genned source files
py_example-gen: debug/py_example-dir/src5/example.i.cpp 

#-- py_example: clean files in this target
py_example-clean:
	@rm -f debug/py_example-dir/src5/example.i.cpp/*.cpp

# ==== swig_py_test

#-- swig_py_test: initialize for debug build
swig_py_test-init:
	@mkdir -p debug
	@mkdir -p debug/swig_py_test-dir/debug/py_example-dir/src5

-include debug/swig_py_test-dir/debug/py_example-dir/src5/example.i.cpp.d
debug/swig_py_test-dir/debug/py_example-dir/src5/example.i.cpp.o: debug/py_example-dir/src5/example.i.cpp
	g++ -MMD -fPIC  -c "-I/usr/include/python3.12"  -D_GNU_SOURCE -std=c++20  debug/py_example-dir/src5/example.i.cpp -o debug/swig_py_test-dir/debug/py_example-dir/src5/example.i.cpp.o

#-- swig_py_test: build source files
swig_py_test-build: debug/swig_py_test-dir/debug/py_example-dir/src5/example.i.cpp.o 

debug/libswig_py_test.so: debug/swig_py_test-dir/debug/py_example-dir/src5/example.i.cpp.o 
	g++ -MMD --shared -fPIC debug/swig_py_test-dir/debug/py_example-dir/src5/example.i.cpp.o     -o debug/libswig_py_test.so

#-- swig_py_test: link
swig_py_test-shared: debug/libswig_py_test.so

#-- swig_py_test: clean files in this target
swig_py_test-clean:
	@rm -f debug/swig_py_test-dir/py_example-dir/src5/*.o
	@rm -f debug/swig_py_test-dir/py_example-dir/src5/*.d
	@rm -f debug/libswig_py_test.so

# ==== rb_example

#-- rb_example: initialize for debug build
rb_example-init:
	@mkdir -p debug
	@mkdir -p debug/rb_example-dir/src5

debug/rb_example-dir/src5/example.i.c: src5/example.i
	swig -ruby  -o debug/rb_example-dir/src5/example.i.c src5/example.i 

#-- rb_example: genned source files
rb_example-gen: debug/rb_example-dir/src5/example.i.c 

#-- rb_example: clean files in this target
rb_example-clean:
	@rm -f debug/rb_example-dir/src5/example.i.c/*.c

# ==== swig_rb_test

#-- swig_rb_test: initialize for debug build
swig_rb_test-init:
	@mkdir -p debug
	@mkdir -p debug/swig_rb_test-dir/debug/rb_example-dir/src5

-include debug/swig_rb_test-dir/debug/rb_example-dir/src5/example.i.c.d
debug/swig_rb_test-dir/debug/rb_example-dir/src5/example.i.c.o: debug/rb_example-dir/src5/example.i.c
	g++ -MMD -fPIC  -c "-I/usr/include/ruby-3.2.0" "-I/usr/include/x86_64-linux-gnu/ruby-3.2.0"  -D_GNU_SOURCE -std=c++20  debug/rb_example-dir/src5/example.i.c -o debug/swig_rb_test-dir/debug/rb_example-dir/src5/example.i.c.o

#-- swig_rb_test: build source files
swig_rb_test-build: debug/swig_rb_test-dir/debug/rb_example-dir/src5/example.i.c.o 

debug/libswig_rb_test.so: debug/swig_rb_test-dir/debug/rb_example-dir/src5/example.i.c.o 
	g++ -MMD --shared -fPIC debug/swig_rb_test-dir/debug/rb_example-dir/src5/example.i.c.o   -L/usr/lib   -o debug/libswig_rb_test.so

#-- swig_rb_test: link
swig_rb_test-shared: debug/libswig_rb_test.so

#-- swig_rb_test: clean files in this target
swig_rb_test-clean:
	@rm -f debug/swig_rb_test-dir/rb_example-dir/src5/*.o
	@rm -f debug/swig_rb_test-dir/rb_example-dir/src5/*.d
	@rm -f debug/libswig_rb_test.so

# ==== js_example

#-- js_example: initialize for debug build
js_example-init:
	@mkdir -p debug
	@mkdir -p debug/js_example-dir/src5

debug/js_example-dir/src5/example.i.cpp: src5/example.i
	swig -javascript -napi -c++  -o debug/js_example-dir/src5/example.i.cpp src5/example.i 

#-- js_example: genned source files
js_example-gen: debug/js_example-dir/src5/example.i.cpp 

#-- js_example: clean files in this target
js_example-clean:
	@rm -f debug/js_example-dir/src5/example.i.cpp/*.cpp

# ==== man1
#-- run sample manual commands
man1: log_static
	@echo "line1 - sample command line"
	@echo "line2 - sample command line"

#-- clean files
clean: core-clean blink-clean blink2-clean ut-clean hello_c-clean c_static-clean test_c_static-clean c_shared-clean test_c_shared-clean hello-clean cpiptest-clean log_static-clean log_test_static-clean log_shared-clean log_test_shared-clean py_example-clean swig_py_test-clean rb_example-clean swig_rb_test-clean js_example-clean man1-clean 

help:
	@printf "Available targets:\n"
	@printf "  [32;01mall                                [0m build all\n"
	@printf "  [32;01mblink                              [0m build blink\n"
	@printf "    [32;01mblink-build                        [0m blink: build sketch\n"
	@printf "    [32;01mblink-clean                        [0m blink: clean files in this target\n"
	@printf "    [32;01mblink-init                         [0m blink: initialize for debug build\n"
	@printf "    [32;01mblink-link                         [0m blink: link sketch and core\n"
	@printf "    [32;01mblink-upload                       [0m blink: upload to arduino\n"
	@printf "  [32;01mblink2                             [0m build blink2\n"
	@printf "    [32;01mblink2-build                       [0m blink2: build sketch\n"
	@printf "    [32;01mblink2-clean                       [0m blink2: clean files in this target\n"
	@printf "    [32;01mblink2-init                        [0m blink2: initialize for debug build\n"
	@printf "    [32;01mblink2-link                        [0m blink2: link sketch and core\n"
	@printf "    [32;01mblink2-upload                      [0m blink2: upload to arduino\n"
	@printf "  [32;01mc_shared                           [0m build c_shared\n"
	@printf "    [32;01mc_shared-build                     [0m c_shared: build source files\n"
	@printf "    [32;01mc_shared-clean                     [0m c_shared: clean files in this target\n"
	@printf "    [32;01mc_shared-init                      [0m c_shared: initialize for debug build\n"
	@printf "    [32;01mc_shared-shared                    [0m c_shared: link\n"
	@printf "  [32;01mc_static                           [0m build c_static\n"
	@printf "    [32;01mc_static-build                     [0m c_static: build source files\n"
	@printf "    [32;01mc_static-clean                     [0m c_static: clean files in this target\n"
	@printf "    [32;01mc_static-init                      [0m c_static: initialize for debug build\n"
	@printf "    [32;01mc_static-shared                    [0m c_static: link\n"
	@printf "  [32;01mclean                              [0m clean files\n"
	@printf "  [32;01mcore                               [0m build core\n"
	@printf "    [32;01mcore-build                         [0m core: compile arduino core source files\n"
	@printf "    [32;01mcore-clean                         [0m core: clean files in this target\n"
	@printf "    [32;01mcore-init                          [0m core: initialize for debug build\n"
	@printf "    [32;01mcore-link                          [0m core: create arduino core library\n"
	@printf "  [32;01mcpiptest                           [0m build cpiptest\n"
	@printf "    [32;01mcpiptest-build                     [0m cpiptest: build source files\n"
	@printf "    [32;01mcpiptest-clean                     [0m cpiptest: clean files in this target\n"
	@printf "    [32;01mcpiptest-init                      [0m cpiptest: initialize for debug build\n"
	@printf "    [32;01mcpiptest-link                      [0m cpiptest: link\n"
	@printf "    [32;01mcpiptest-run                       [0m cpiptest: run executable\n"
	@printf "  [32;01mhello                              [0m build hello\n"
	@printf "    [32;01mhello-build                        [0m hello: build source files\n"
	@printf "    [32;01mhello-clean                        [0m hello: clean files in this target\n"
	@printf "    [32;01mhello-init                         [0m hello: initialize for debug build\n"
	@printf "    [32;01mhello-link                         [0m hello: link\n"
	@printf "    [32;01mhello-run                          [0m hello: run executable\n"
	@printf "  [32;01mhello_c                            [0m build hello_c\n"
	@printf "    [32;01mhello_c-build                      [0m hello_c: build source files\n"
	@printf "    [32;01mhello_c-clean                      [0m hello_c: clean files in this target\n"
	@printf "    [32;01mhello_c-init                       [0m hello_c: initialize for debug build\n"
	@printf "    [32;01mhello_c-link                       [0m hello_c: link\n"
	@printf "    [32;01mhello_c-run                        [0m hello_c: run executable\n"
	@printf "  [32;01mhelp                               [0m this help info\n"
	@printf "  [32;01mjs_example                         [0m build js_example\n"
	@printf "    [32;01mjs_example-clean                   [0m js_example: clean files in this target\n"
	@printf "    [32;01mjs_example-gen                     [0m js_example: genned source files\n"
	@printf "    [32;01mjs_example-init                    [0m js_example: initialize for debug build\n"
	@printf "  [32;01mlog_shared                         [0m build log_shared\n"
	@printf "    [32;01mlog_shared-build                   [0m log_shared: build source files\n"
	@printf "    [32;01mlog_shared-clean                   [0m log_shared: clean files in this target\n"
	@printf "    [32;01mlog_shared-init                    [0m log_shared: initialize for debug build\n"
	@printf "    [32;01mlog_shared-shared                  [0m log_shared: link\n"
	@printf "  [32;01mlog_static                         [0m build log_static\n"
	@printf "    [32;01mlog_static-build                   [0m log_static: build source files\n"
	@printf "    [32;01mlog_static-clean                   [0m log_static: clean files in this target\n"
	@printf "    [32;01mlog_static-init                    [0m log_static: initialize for debug build\n"
	@printf "    [32;01mlog_static-shared                  [0m log_static: link\n"
	@printf "  [32;01mlog_test_shared                    [0m build log_test_shared\n"
	@printf "    [32;01mlog_test_shared-build              [0m log_test_shared: build source files\n"
	@printf "    [32;01mlog_test_shared-clean              [0m log_test_shared: clean files in this target\n"
	@printf "    [32;01mlog_test_shared-init               [0m log_test_shared: initialize for debug build\n"
	@printf "    [32;01mlog_test_shared-link               [0m log_test_shared: link\n"
	@printf "    [32;01mlog_test_shared-run                [0m log_test_shared: run executable\n"
	@printf "  [32;01mlog_test_static                    [0m build log_test_static\n"
	@printf "    [32;01mlog_test_static-build              [0m log_test_static: build source files\n"
	@printf "    [32;01mlog_test_static-clean              [0m log_test_static: clean files in this target\n"
	@printf "    [32;01mlog_test_static-init               [0m log_test_static: initialize for debug build\n"
	@printf "    [32;01mlog_test_static-link               [0m log_test_static: link\n"
	@printf "    [32;01mlog_test_static-run                [0m log_test_static: run executable\n"
	@printf "  [32;01mman1                               [0m run sample manual commands\n"
	@printf "  [32;01mpy_example                         [0m build py_example\n"
	@printf "    [32;01mpy_example-clean                   [0m py_example: clean files in this target\n"
	@printf "    [32;01mpy_example-gen                     [0m py_example: genned source files\n"
	@printf "    [32;01mpy_example-init                    [0m py_example: initialize for debug build\n"
	@printf "  [32;01mrb_example                         [0m build rb_example\n"
	@printf "    [32;01mrb_example-clean                   [0m rb_example: clean files in this target\n"
	@printf "    [32;01mrb_example-gen                     [0m rb_example: genned source files\n"
	@printf "    [32;01mrb_example-init                    [0m rb_example: initialize for debug build\n"
	@printf "  [32;01mswig_py_test                       [0m build swig_py_test\n"
	@printf "    [32;01mswig_py_test-build                 [0m swig_py_test: build source files\n"
	@printf "    [32;01mswig_py_test-clean                 [0m swig_py_test: clean files in this target\n"
	@printf "    [32;01mswig_py_test-init                  [0m swig_py_test: initialize for debug build\n"
	@printf "    [32;01mswig_py_test-shared                [0m swig_py_test: link\n"
	@printf "  [32;01mswig_rb_test                       [0m build swig_rb_test\n"
	@printf "    [32;01mswig_rb_test-build                 [0m swig_rb_test: build source files\n"
	@printf "    [32;01mswig_rb_test-clean                 [0m swig_rb_test: clean files in this target\n"
	@printf "    [32;01mswig_rb_test-init                  [0m swig_rb_test: initialize for debug build\n"
	@printf "    [32;01mswig_rb_test-shared                [0m swig_rb_test: link\n"
	@printf "  [32;01mtest_c_shared                      [0m build test_c_shared\n"
	@printf "    [32;01mtest_c_shared-build                [0m test_c_shared: build source files\n"
	@printf "    [32;01mtest_c_shared-clean                [0m test_c_shared: clean files in this target\n"
	@printf "    [32;01mtest_c_shared-init                 [0m test_c_shared: initialize for debug build\n"
	@printf "    [32;01mtest_c_shared-link                 [0m test_c_shared: link\n"
	@printf "    [32;01mtest_c_shared-run                  [0m test_c_shared: run executable\n"
	@printf "  [32;01mtest_c_static                      [0m build test_c_static\n"
	@printf "    [32;01mtest_c_static-build                [0m test_c_static: build source files\n"
	@printf "    [32;01mtest_c_static-clean                [0m test_c_static: clean files in this target\n"
	@printf "    [32;01mtest_c_static-init                 [0m test_c_static: initialize for debug build\n"
	@printf "    [32;01mtest_c_static-link                 [0m test_c_static: link\n"
	@printf "    [32;01mtest_c_static-run                  [0m test_c_static: run executable\n"
	@printf "  [32;01mut                                 [0m build ut\n"
	@printf "    [32;01mut-build                           [0m ut: build source files\n"
	@printf "    [32;01mut-clean                           [0m ut: clean files in this target\n"
	@printf "    [32;01mut-cov                             [0m ut: show coverage\n"
	@printf "    [32;01mut-cov-reset                       [0m ut: reset coverage info\n"
	@printf "    [32;01mut-init                            [0m ut: initialize for debug build\n"
	@printf "    [32;01mut-link                            [0m ut: link\n"
	@printf "    [32;01mut-run                             [0m ut: run executable\n"
	@printf "\n"
