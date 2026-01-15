# TODO

#### hi:

* check package opengl: make it work on macos & win/msys2
* make common, internal functions private. replace all public variables with a property/fn if possible.
    * target_base_min:
        * [m] add_rule(rule)
        * [m] add_clean(pattern)
        * [p] rules
        * [p] clean
        * [p] help
        * [m] gen_clean()
        * [p] lines
    * others in all targets and base classes

* cfg.gbl: add release mode
    * add ability to pass a CLI param to ./do_gen
    * set gbl.set_build_dir() based on the param
    * once Makefile is set, the do_build, do_ut, etc. should work the same i.e. no CLI parm
    * gtest should use Debug always
    * if set_release() is done and release exists, then a make clean is done?

* add: ability to add manual commands to any target
    * e.g. tgt.add_command('echo abc')
    * may need another arg location='start' or 'last' (i.e. prepend or append)
    
#### med

* check if other FQBNs work, Current: arduino:avr:nano:cpu=atmega328old
* set_executable: change the final executable's filename. Current: the target name.
* gen: warns if any of calls are missing; unique per target type
* other cmake: these needed?
    * add_compile_definitions()
    * target_compile_features()
* do_ver?: add test "make --just-print all"
* convert all target_base and target_base_min to private variables where possible

#### lo:

* call 'make' from gen.py; pass args to gen.py to make
* check if Makefile needs to be genned:
    * gather all source files first; then gen all .o lines
    * use os.path.getmtime(file) to get epoch seconds of file modify times
    * use XOR of each time in a running total
    * save to debug/cfg.json
    * if XOR of this run is different from XOR of prev run, then gen Makefile, otherwise no changes
