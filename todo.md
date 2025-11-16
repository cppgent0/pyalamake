# TODO

#### hi:

* check if other FQBNs work, Cirrent: arduino:avr:nano:cpu=atmega328old


* convert all target_base and target_base_min to private variables where possible
* add api.md:
    * doc all public functions

* ver: add target_c_lib
* ver: add target_cpp_lib
* ver: add target_swig
* ver: add target_manual
* ver: finish up pyalamake

* cfg.gbl: add release mode
    * add ability to pass a CLI param to ./do_gen
    * set gbl.set_build_dir() based on the param
    * once Makefile is set, the do_build, do_ut, etc. should work the same i.e. no CLI parm
    * gtest should use Debug always
    * if set_release() is done and release exists, then a make clean is done?

* do_ver?: add test "make --just-print all"
* do_ver?: run makefile and check files created and cleaned in debug/*

#### med

* add: ability to add_dependency([targets]) (see target_manual)
* set_executable: change the final executable's filename. Current: the target name.
* gen: warns if any of calls are missing; unique per target type
* other cmake: these needed?
    * target_precompile_headers()
    * add_compile_definitions()
    * target_compile_features()

#### lo:

* fix logger to use class instance, not class methods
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
