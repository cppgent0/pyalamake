.phony: current_os
OS_NAME := $(shell  c:/msys64/usr/bin/uname.exe -s)
ifeq ($(findstring MINGW64,$(OS_NAME)),MINGW64)
    OS := msys2
    include Makefile.win
else ifeq ($(findstring MSYS,$(OS_NAME)),MSYS)
    # for CLion
    OS := msys2
    include Makefile.win
else
    OS_NAME := $(shell uname -s)
    ifeq ($(OS_NAME),Linux)
        OS := ubuntu
        include Makefile.ubuntu
    else ifeq ($(OS_NAME),Darwin)
        OS := macos
        include Makefile.macos
    else
        # Handle other operating systems or raise an error
        $(error Unsupported operating system: "$(OS_NAME)")
        $(error select one of: Linux, Darwin, MINGW64)
    endif
endif

current_os:
	@echo "Current OS: $(OS), uname: $(OS_NAME)"
