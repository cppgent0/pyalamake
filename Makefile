TARGET = tgt_blink2

.PHONY : all clean init build link build_core link_core
## build all
all: init build core link

ARDUINO_DIR = /usr/share/arduino

CC = $(ARDUINO_DIR)/hardware/tools/avr/bin/avr-gcc
CPP = $(ARDUINO_DIR)/hardware/tools/avr/bin/avr-g++
AR = $(ARDUINO_DIR)/hardware/tools/avr/bin/avr-ar
OBJ_COPY = $(ARDUINO_DIR)/hardware/tools/avr/bin/avr-objcopy

F_CPU = 16000000
MCU = atmega328p

GENERAL_FLAGS = -c -g -Os -Wall -ffunction-sections -fdata-sections -mmcu=$(MCU) -DF_CPU=$(F_CPU)L -MMD -DUSB_VID=null -DUSB_PID=null -DARDUINO=106
CPP_FLAGS = $(GENERAL_FLAGS) -fno-exceptions -std=c++11
CC_FLAGS  = $(GENERAL_FLAGS)
INCLUDE_FILES = "-I$(ARDUINO_DIR)/hardware/arduino/avr/cores/arduino" "-I$(ARDUINO_DIR)/hardware/arduino/avr/variants/standard" "-Isrc" 
LIBRARY_DIR = $(ARDUINO_DIR)/hardware/arduino/avr/cores/arduino

BUILD_DIR=debug

## initialize for debug build
init:
	mkdir -p debug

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
CORELIB=$(BUILD_DIR)/core.a

## build core
core: core_compile core_link

$(BUILD_DIR)/Stream.cpp.o: $(LIBRARY_DIR)/Stream.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/Stream.cpp -o $(BUILD_DIR)/Stream.cpp.o
$(BUILD_DIR)/WMath.cpp.o: $(LIBRARY_DIR)/WMath.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/WMath.cpp -o $(BUILD_DIR)/WMath.cpp.o
$(BUILD_DIR)/HardwareSerial3.cpp.o: $(LIBRARY_DIR)/HardwareSerial3.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/HardwareSerial3.cpp -o $(BUILD_DIR)/HardwareSerial3.cpp.o
$(BUILD_DIR)/main.cpp.o: $(LIBRARY_DIR)/main.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/main.cpp -o $(BUILD_DIR)/main.cpp.o
$(BUILD_DIR)/Print.cpp.o: $(LIBRARY_DIR)/Print.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/Print.cpp -o $(BUILD_DIR)/Print.cpp.o
$(BUILD_DIR)/IPAddress.cpp.o: $(LIBRARY_DIR)/IPAddress.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/IPAddress.cpp -o $(BUILD_DIR)/IPAddress.cpp.o
$(BUILD_DIR)/PluggableUSB.cpp.o: $(LIBRARY_DIR)/PluggableUSB.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/PluggableUSB.cpp -o $(BUILD_DIR)/PluggableUSB.cpp.o
$(BUILD_DIR)/HardwareSerial2.cpp.o: $(LIBRARY_DIR)/HardwareSerial2.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/HardwareSerial2.cpp -o $(BUILD_DIR)/HardwareSerial2.cpp.o
$(BUILD_DIR)/new.cpp.o: $(LIBRARY_DIR)/new.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/new.cpp -o $(BUILD_DIR)/new.cpp.o
$(BUILD_DIR)/USBCore.cpp.o: $(LIBRARY_DIR)/USBCore.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/USBCore.cpp -o $(BUILD_DIR)/USBCore.cpp.o
$(BUILD_DIR)/HardwareSerial1.cpp.o: $(LIBRARY_DIR)/HardwareSerial1.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/HardwareSerial1.cpp -o $(BUILD_DIR)/HardwareSerial1.cpp.o
$(BUILD_DIR)/WString.cpp.o: $(LIBRARY_DIR)/WString.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/WString.cpp -o $(BUILD_DIR)/WString.cpp.o
$(BUILD_DIR)/CDC.cpp.o: $(LIBRARY_DIR)/CDC.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/CDC.cpp -o $(BUILD_DIR)/CDC.cpp.o
$(BUILD_DIR)/HardwareSerial0.cpp.o: $(LIBRARY_DIR)/HardwareSerial0.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/HardwareSerial0.cpp -o $(BUILD_DIR)/HardwareSerial0.cpp.o
$(BUILD_DIR)/HardwareSerial.cpp.o: $(LIBRARY_DIR)/HardwareSerial.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/HardwareSerial.cpp -o $(BUILD_DIR)/HardwareSerial.cpp.o
$(BUILD_DIR)/Tone.cpp.o: $(LIBRARY_DIR)/Tone.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/Tone.cpp -o $(BUILD_DIR)/Tone.cpp.o
$(BUILD_DIR)/abi.cpp.o: $(LIBRARY_DIR)/abi.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/abi.cpp -o $(BUILD_DIR)/abi.cpp.o

$(BUILD_DIR)/wiring_shift.c.o: $(LIBRARY_DIR)/wiring_shift.c
	$(CC) $(CC_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/wiring_shift.c -o $(BUILD_DIR)/wiring_shift.c.o
$(BUILD_DIR)/hooks.c.o: $(LIBRARY_DIR)/hooks.c
	$(CC) $(CC_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/hooks.c -o $(BUILD_DIR)/hooks.c.o
$(BUILD_DIR)/wiring_analog.c.o: $(LIBRARY_DIR)/wiring_analog.c
	$(CC) $(CC_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/wiring_analog.c -o $(BUILD_DIR)/wiring_analog.c.o
$(BUILD_DIR)/wiring_pulse.c.o: $(LIBRARY_DIR)/wiring_pulse.c
	$(CC) $(CC_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/wiring_pulse.c -o $(BUILD_DIR)/wiring_pulse.c.o
$(BUILD_DIR)/wiring.c.o: $(LIBRARY_DIR)/wiring.c
	$(CC) $(CC_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/wiring.c -o $(BUILD_DIR)/wiring.c.o
$(BUILD_DIR)/wiring_digital.c.o: $(LIBRARY_DIR)/wiring_digital.c
	$(CC) $(CC_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/wiring_digital.c -o $(BUILD_DIR)/wiring_digital.c.o
$(BUILD_DIR)/WInterrupts.c.o: $(LIBRARY_DIR)/WInterrupts.c
	$(CC) $(CC_FLAGS) $(INCLUDE_FILES) $(LIBRARY_DIR)/WInterrupts.c -o $(BUILD_DIR)/WInterrupts.c.o

## compile core source files
core_compile:  $(LIBRARY_DIR)/Stream.cpp $(LIBRARY_DIR)/WMath.cpp $(LIBRARY_DIR)/HardwareSerial3.cpp $(LIBRARY_DIR)/main.cpp $(LIBRARY_DIR)/Print.cpp $(LIBRARY_DIR)/IPAddress.cpp $(LIBRARY_DIR)/PluggableUSB.cpp $(LIBRARY_DIR)/HardwareSerial2.cpp $(LIBRARY_DIR)/new.cpp $(LIBRARY_DIR)/USBCore.cpp $(LIBRARY_DIR)/HardwareSerial1.cpp $(LIBRARY_DIR)/WString.cpp $(LIBRARY_DIR)/CDC.cpp $(LIBRARY_DIR)/HardwareSerial0.cpp $(LIBRARY_DIR)/HardwareSerial.cpp $(LIBRARY_DIR)/Tone.cpp $(LIBRARY_DIR)/abi.cpp $(LIBRARY_DIR)/wiring_shift.c $(LIBRARY_DIR)/hooks.c $(LIBRARY_DIR)/wiring_analog.c $(LIBRARY_DIR)/wiring_pulse.c $(LIBRARY_DIR)/wiring.c $(LIBRARY_DIR)/wiring_digital.c $(LIBRARY_DIR)/WInterrupts.c

## create core library
core_link: $(CORELIB)

$(CORELIB): $(BUILD_DIR)/Stream.cpp.o $(BUILD_DIR)/WMath.cpp.o $(BUILD_DIR)/HardwareSerial3.cpp.o $(BUILD_DIR)/main.cpp.o $(BUILD_DIR)/Print.cpp.o $(BUILD_DIR)/IPAddress.cpp.o $(BUILD_DIR)/PluggableUSB.cpp.o $(BUILD_DIR)/HardwareSerial2.cpp.o $(BUILD_DIR)/new.cpp.o $(BUILD_DIR)/USBCore.cpp.o $(BUILD_DIR)/HardwareSerial1.cpp.o $(BUILD_DIR)/WString.cpp.o $(BUILD_DIR)/CDC.cpp.o $(BUILD_DIR)/HardwareSerial0.cpp.o $(BUILD_DIR)/HardwareSerial.cpp.o $(BUILD_DIR)/Tone.cpp.o $(BUILD_DIR)/abi.cpp.o $(BUILD_DIR)/wiring_shift.c.o $(BUILD_DIR)/hooks.c.o $(BUILD_DIR)/wiring_analog.c.o $(BUILD_DIR)/wiring_pulse.c.o $(BUILD_DIR)/wiring.c.o $(BUILD_DIR)/wiring_digital.c.o $(BUILD_DIR)/WInterrupts.c.o
	rm -f $(BUILD_DIR)/core.a
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/Stream.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/WMath.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/HardwareSerial3.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/main.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/Print.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/IPAddress.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/PluggableUSB.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/HardwareSerial2.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/new.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/USBCore.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/HardwareSerial1.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/WString.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/CDC.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/HardwareSerial0.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/HardwareSerial.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/Tone.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/abi.cpp.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/wiring_shift.c.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/hooks.c.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/wiring_analog.c.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/wiring_pulse.c.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/wiring.c.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/wiring_digital.c.o
	$(AR) rcs $(CORELIB) $(BUILD_DIR)/WInterrupts.c.o

$(BUILD_DIR)/src/blink.cpp.o: src/blink.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) src/blink.cpp -o $(BUILD_DIR)/src/blink.cpp.o
$(BUILD_DIR)/src/common.cpp.o: src/common.cpp
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) src/common.cpp -o $(BUILD_DIR)/src/common.cpp.o

## build sketch
build: src/blink.cpp src/common.cpp 

ELF = $(BUILD_DIR)/$(TARGET).elf
EEP = $(BUILD_DIR)/$(TARGET).eep
HEX = $(BUILD_DIR)/$(TARGET).hex

## link sketch and core
link: $(APPLIB) core_link $(HEX)

$(ELF): $(BUILD_DIR)/src/blink.cpp.o $(BUILD_DIR)/src/common.cpp.o 
	$(CC) -Os -Wl,--gc-sections -mmcu=$(MCU) -o $(ELF) $(BUILD_DIR)/src/blink.cpp.o $(BUILD_DIR)/src/common.cpp.o  $(CORELIB) -lm

$(EEP): $(APPLIB)
	$(OBJ_COPY) -O ihex -j .eeprom --set-section-flags=.eeprom=alloc,load --no-change-warnings --change-section-lma .eeprom=0 $(ELF) $(EEP)

$(HEX): $(APPLIB) $(ELF) $(EEP)
	$(OBJ_COPY) -O ihex -R .eeprom $(ELF) $(HEX)

AVRDUDE_DIR = /usr/share/arduino/hardware/tools
AVRDUDE = $(AVRDUDE_DIR)/avrdude
AVRDUDE_CONF = $(AVRDUDE_DIR)/avrdude.conf
AVRDUDE_PROTOCOL = arduino
AVRDUDE_ARGS = -C$(AVRDUDE_CONF) -p$(MCU) -c$(AVRDUDE_PROTOCOL) -P/dev/ttyUSB0 -b57600

## upload to arduino
upload: link
	$(AVRDUDE) -v $(AVRDUDE_ARGS) -D -Uflash:w:$(HEX):i -Ueeprom:w:$(EEP):i

## clean files
clean:
	rm -f $(BUILD_DIR)/*.o
	rm -f $(BUILD_DIR)/*.d
	rm -f $(BUILD_DIR)/*.a
	rm -f $(BUILD_DIR)/*.hex
	rm -f $(BUILD_DIR)/*.eep
	rm -f $(BUILD_DIR)/*.elf

