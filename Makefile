MAIN_SKETCH = blink.cpp
APPBIN = $(BUILD_DIR)/$(MAIN_SKETCH).o

default: all
-include make-common
-include make-core
-include make-link
-include make-upload
-include make-clean

.PHONY : all clean init build link build_core link_core

## build all
all: init build core link

## initialize for debug build
init:
	mkdir -p debug

## build sketch
build: $(APPBIN)

$(APPBIN): $(MAIN_SKETCH)
	$(CPP) $(CPP_FLAGS) $(INCLUDE_FILES) $(MAIN_SKETCH) -o $(APPBIN)

