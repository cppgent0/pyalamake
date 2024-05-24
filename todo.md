# TODO

#### hi:

* gen.py calls another .py that defines:
    * board id
    * overrides or adds compilation args
    * gen: warns if any of these are missing

* move port and avrdude_baudrate to Arduino subclass?

* move core objects to debug/core/*
* call make from gen.py; pass args to gen.py to make

* add 2nd target e.g. ut
    * uses another compiler and linker
    * how to do GTEST?

* move creation of build subdirs to makefile in init: target?
* fix -j 6 issue
* get .h in core and src dirs; make them dependencies

* get link and upload params from arduino/boards.txt

* check if Makefile needs to be genned:
    * gather all source files first; then gen all .o lines
    * use os.path.getmtime(file) to get epoch seconds of file modify times
    * use XOR of each time in a running total
    * save to debug/cfg.json
    * if XOR of this run is different from XOR of prev run, then gen Makefile, otherwise no changes

* get release mode

#### med

* None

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