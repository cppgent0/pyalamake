# TODO

#### hi:

* get rid of references to xplat_utils functions. 

* ver: add target_cpp_lib
* ver: add target_swig
* ver: finish up pyalamake
* refactor common cpp_target, arduino_target, etc. to target_base

* alamake: add --quiet mode? i.e. prepend all with '@'

* cfg.gbl: add release mode
    * add ability to pass a CLI param to ./do_gen
    * set gbl.set_build_dir() based on the param
    * once Makefile is set, the do_build, do_ut, etc. should work the same i.e. no CLI parm
    * gtest should use Debug always
    * if set_release() is done and release exists, then a make clean is done?

* do_ver?: add test "make --just-print all"
* do_ver?: run makefile and check files created and cleaned in debug/*

#### ver

* other cmake: these needed?
    * target_precompile_headers()
    * add_compile_definitions()
    * target_compile_features()

#### med

* fix logger to use class instance, not class methods
* cfg.gbl: ability to override compiler (c++ vs g++)
* add: ability to add_dependency([targets])

* set_executable: change the final executable's filename. Current: the target name.
* set_compiler: sets compiler (e.g. 'g++') for the current target
    * handle c++ and c in one target

* get .h in core and app dirs; make them dependencies; if possible use .d files? see arduinco-core
    * touch .h; should cause recompile
* gen: warns if any of calls are missing; unique per target type

#### lo:

* cross-platform:
    * updates for win/msys2
    * add equiv. to find_package to find Arduino and gtest

* call make from gen.py; pass args to gen.py to make
* check if Makefile needs to be genned:
    * gather all source files first; then gen all .o lines
    * use os.path.getmtime(file) to get epoch seconds of file modify times
    * use XOR of each time in a running total
    * save to debug/cfg.json
    * if XOR of this run is different from XOR of prev run, then gen Makefile, otherwise no changes
