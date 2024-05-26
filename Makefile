.PHONY : all clean help  arduino-core arduino-core-compile arduino-core-link blink blink-init blink-build blink-link hello hello-init hello-build hello-link
## build all
all:  arduino-core arduino-core-compile arduino-core-link blink blink-init blink-build blink-link hello hello-init hello-build hello-link
## build arduino-core
arduino-core: arduino-core-compile arduino-core-link
## build blink
blink: blink-init blink-build blink-link
## build hello
hello: hello-init hello-build hello-link

-include Makefile-arduino-core
-include Makefile-blink
-include Makefile-hello

## clean files
clean:
	rm -f debug/arduino-core.a
	rm -f debug/arduino_core/*.o
	rm -f debug/arduino_core/*.d
	rm -f debug/blink.elf
	rm -f debug/blink.eep
	rm -f debug/blink.hex
	rm -f debug/src/*.o
	rm -f debug/src/*.d
	rm -f debug/hello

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
