# TODO

#### hi:

* ver: verify target_base: add_link_files(), add_link_libraries()
* in check()?: check existence of all dirs/files named; use WARN
    * include dirs
    * source files
    * source dirs

* arduino: add ability to name & compile an arduino library

#### hi2

How to test?

* gtest: add link_libraries() and link_files()
* all: add_link_libraries and add_link_files (e.g. see ut gtest_main)

#### ver

* Note cmake: target_sources()
* set_sources: overrides current source list (including global ones)
* [DONE] add_sources: append additional source files for this target
* [DONE] sources: returns source file list

* Note cmake: target_include_directories()
* set_include_directories: overrides current include libraries (including global ones)
* [DONE] add_include_directories: append additional include libraries for this target
* [DONE] include_directories: returns current compile options

* Note cmake: target_compile_options()
* set_compile_options: overrides current compile options (including global ones)
* add_compile_options: append additional compile options for this target
* compile_options: returns current compile options

* Note cmake: target_link_libraries(); these need "-l" prefix
* set_link_libraries: overrides current link libraries (including any previously set)
* [DONE] add_link_libraries: append additional link libraries for this target
* link_libraries: returns current link libraries

* note: these don't nead "-l" prefix
* set_link_files: overrides current link libraries (including any previously set)
* [DONE] add_link_files: append additional link libraries for this target; must have full name of libary or full path
* link_files: returns current link libraries

* Note cmake: target_link_directories()
* set_link_directories: overrides current link directories (including any previously set)
* add_link_directories: append additional link directories for this target
* link_directories: returns current link directories

* Note cmake: target_link_options()
* set_link_options: overrides current link options (including global ones)
* add_link_options: append additional link options for this target
* link_options: returns current link options

* other cmake: these needed?
    * target_precompile_headers()
    * add_compile_definitions()
    * target_compile_features()

* do_ver: add test? "make --just-print all"
* do_ver: run makefile and check files created and cleaned in debug/*

#### med

* fix logger to use class instance, not class methods
* cfg.gbl: ability to override compiler (c++ vs g++)
* cfg.gbl: add release mode
* add: ability to add_dependency([targets])
* add: add_link_libraries

* set_executable: change the final executable's filename. Current: the target name.
* set_compiler: sets compiler (e.g. 'g++') for the current target
    * handle c++ and c in one target

* get .h in core and app dirs; make them dependencies; if possible use .d files? see arduinco-core
    * touch .h; should cause recompile
* refactor common cpp_target, arduino_target, etc. to target_base
* gen: warns if any of calls are missing; unique per target type

#### lo:

* cross-platform:
    * updates for macos
    * updates for win/msys2
    * add equiv. to find_package to find Arduino and gtest

* call make from gen.py; pass args to gen.py to make
* check if Makefile needs to be genned:
    * gather all source files first; then gen all .o lines
    * use os.path.getmtime(file) to get epoch seconds of file modify times
    * use XOR of each time in a running total
    * save to debug/cfg.json
    * if XOR of this run is different from XOR of prev run, then gen Makefile, otherwise no changes
