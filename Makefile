.phony: current_os
ifeq ($(OS),Windows_NT)
    OS_NAME := $(shell  c:/msys64/usr/bin/uname.exe -s)
    ifeq ($(findstring MINGW64,$(OS_NAME)),MINGW64)
        PLATFORM := msys2
        include Makefile.msys2
    else ifeq ($(findstring MSYS,$(OS_NAME)),MSYS)
        # for CLion
        PLATFORM := msys2
        include Makefile.msys2
    else
        # Handle other operating systems or raise an error
        $(error Unsupported windows OS: "$(OS_NAME)")
        $(error select one of: Linux, Darwin, MINGW64)
    endif
else
    OS := "unset"
    OS_NAME := $(shell uname -s)
    ifeq ($(OS_NAME),Linux)
        PLATFORM := ubuntu
        include Makefile.ubuntu
    else ifeq ($(OS_NAME),Darwin)
        PLATFORM := macos
        include Makefile.macos
    else
        # Handle other operating systems or raise an error
        $(error Unsupported OS: "$(OS_NAME)")
        $(error select one of: Linux, Darwin, MINGW64)
    endif
endif

current_os:
	@echo "Current platform:$(PLATFORM), uname:$(OS_NAME), OS:$(OS)"
