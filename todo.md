# TODO

#### hi:

* add rule for each target that compiles and builds it
    * all does  "all:  target1 target2"
    * target1: target1-init target1- etc.
  
* clean rule:
    * add target exe, elf, etc to list in clean rule
    * add src/*.o files

* add new rule: run, e.g. make hello-run (equiv to upload?)

* add gtest target; how to do GTEST?

* arduino: add board id
* arduino: fix -j 6 issue
* move creation of build subdirs to makefile in init: target?

* get .h in core and src dirs; make them dependencies
* get release mode

* call make from gen.py; pass args to gen.py to make

* arduino: get link and upload params from arduino/boards.txt

#### med

* gen: warns if any of calls are missing; unique per target type

* check if Makefile needs to be genned:
    * gather all source files first; then gen all .o lines
    * use os.path.getmtime(file) to get epoch seconds of file modify times
    * use XOR of each time in a running total
    * save to debug/cfg.json
    * if XOR of this run is different from XOR of prev run, then gen Makefile, otherwise no changes

* arduino: move core objects to debug/core/*

#### lo:

* None

```text
# make       -> compile the shared library "libfoo.so"
# make clean -> remove the library file and all object files (.o)
# make all   -> clean and compile
SONAME  = libfoo.so
SRC     = lib.c   \
          aa/a1.c \
          aa/a2.c \
          bb/b1.c \
          cc/c1.c
# compilation options
CFLAGS  = -O2 -g -W -Wall -Wno-unused-parameter -Wbad-function-cast -fPIC
# linking options
LDFLAGS = -shared -Wl,-soname,$(SONAME)

# how to compile individual object files
OBJS    = $(SRC:.c=.o)     <=== TRICK
.c.o:                      <=== TRICK 
    $(CC) $(CFLAGS) -c $< -o $@

.PHONY: all clean

# library compilation
$(SONAME): $(OBJS) $(SRC)
    $(CC) $(OBJS) $(LDFLAGS) -o $(SONAME)

# cleaning rule
clean:
    rm -f $(OBJS) $(SONAME) *~

# additional rule
all: clean lib
```