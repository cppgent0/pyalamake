# TODO

make --just-print all

#### hi:

* gen only 1 Makefile; targets publish to lines list; app gens file from lines list
* add some output during gen

* add 2nd arduino target
    * ensure only 1 core
    * ensure target objs and rules don't conflict

* add gtest target; how to do GTEST?

* add README

* refactor common cpp_target and arduino_target to target_base

* move some/all from arduino_target to gen.py functions
* arduino: add board id
* move creation of build subdirs to makefile in init: target?

* get .h in core and app dirs; make them dependencies (if possible)

* add release mode
* call make from gen.py; pass args to gen.py to make
* arduino: get link and upload params from arduino/boards.txt
* add new rule: run, e.g. make hello-run (equiv to upload?)

#### med

* gen: warns if any of calls are missing; unique per target type

* check if Makefile needs to be genned:
    * gather all source files first; then gen all .o lines
    * use os.path.getmtime(file) to get epoch seconds of file modify times
    * use XOR of each time in a running total
    * save to debug/cfg.json
    * if XOR of this run is different from XOR of prev run, then gen Makefile, otherwise no changes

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