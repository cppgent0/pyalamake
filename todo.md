# TODO

#### hi:

* rename gen cmds to be similar to cmake
    * move some/all from arduino_target to gen.py calls
    * arduino: add board id
    * others?

* add do_ver
    * add test? "make --just-print all"

* arduino: current only nano; get link and upload params from arduino/boards.txt

* add rule target-clean (i.e. per target) and then the global clean is just naming those rules
* cpp_target: add new rule: target-run, e.g. make hello-run (equiv to upload?)
    * can CLI args be passed on to the make invocation?

* add cfg.gbl to hold global values for targets
    * ability to override compiler (c++ vs g++)
    * add release mode
* add ability to name an arduino library
* convert to a Pypi module

#### med

* get .h in core and app dirs; make them dependencies; if possible use .d files? see arduinco-core
    * touch .h; should cause recompile
* refactor common cpp_target, arduino_target, etc. to target_base
* add equiv to find_package to find Arduino and gtest
* gen: warns if any of calls are missing; unique per target type

#### lo:

* call make from gen.py; pass args to gen.py to make
* check if Makefile needs to be genned:
    * gather all source files first; then gen all .o lines
    * use os.path.getmtime(file) to get epoch seconds of file modify times
    * use XOR of each time in a running total
    * save to debug/cfg.json
    * if XOR of this run is different from XOR of prev run, then gen Makefile, otherwise no changes
