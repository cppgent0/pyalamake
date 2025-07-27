.phony: current_os
OS_NAME := $(shell uname -s)
ifeq ($(OS_NAME),Linux)
    OS := ubuntu
    include Makefile.ubuntu
else ifeq ($(OS_NAME),Darwin)
    OS := macos
    include Makefile.macos
else ifeq ($(findstring MSYS_NT,$(OS_NAME)),MSYS_NT)
    OS := msys2
    include Makefile.win
else
    # Handle other operating systems or raise an error
    $(error Unsupported operating system: "$(OS_NAME)")
    $(error select one of: Linux, Darwin, MSYS_NT)
endif

current_os:
	@echo "Current OS: $(OS), uname: $(OS_NAME)"
