# TODO

#### hi:

* fix: allow multiple src files; currently uses APPBIN as a single object for linking
* fix: allow subdirs in source file names e.g. src/blink.cpp needs debug/src/blink.o
* gen.py calls another .py that defines:
    * target
    * source files
    * PORT
    * board id
    * overrides or adds compilation args
    * gen: warns if any of these are missing

* call make from gen.py; pass args to gen.py to make

* add 2nd target e.g. ut
    * uses another compiler and linker
    * how to do GTEST?

* fix -j 6 issue
* get .h in core and src dirs; make them dependencies

* get link and upload params from arduino/boards.txt

* check if Makefile needs to be genned:
    * gather all source files first; then gen all .o lines
    * use os.path.getmtime(file) to get epoch seconds of file modify times
    * use XOR of each time in a running total
    * save to debug/cfg.json
    * if XOR of this run is different than XOR of prev run, then gen Makefile, otherwise no changes

* get release mode

#### med

* None

#### lo:

* None
