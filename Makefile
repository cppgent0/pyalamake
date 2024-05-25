.PHONY : all clean blink-init blink-core blink-core-compile blink-core-link blink-build blink-link hello-init hello-build hello-link
## build all
all: blink-init blink-core blink-core-compile blink-core-link blink-build blink-link hello-init hello-build hello-link

-include Makefile-blink
-include Makefile-hello

## clean files
clean:
	rm -f $(BUILD_DIR)/*.o
	rm -f $(BUILD_DIR)/*.d
	rm -f $(BUILD_DIR)/*.a
	rm -f $(BUILD_DIR)/*.hex
	rm -f $(BUILD_DIR)/*.eep
	rm -f $(BUILD_DIR)/*.elf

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
