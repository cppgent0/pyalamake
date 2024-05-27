# TODO

#### hi:

* add gtest target; how to do GTEST?
    * ut show coverage


* refactor common cpp_target, arduino_target, etc. to target_base

* move some/all from arduino_target to gen.py calls
    * arduino: add board id
    * others?
* add release mode

* arduino: current only nano; get link and upload params from arduino/boards.txt

* rename alamake to pyalamake for generating pypi
* convert to a Pypi module

* add test? "make --just-print all"

#### med

* get .h in core and app dirs; make them dependencies; if possible use .d files? see arduinco-core

* call make from gen.py; pass args to gen.py to make
* gen: warns if any of calls are missing; unique per target type
* cpp_target: add new rule: run, e.g. make hello-run (equiv to upload?)

* check if Makefile needs to be genned:
    * gather all source files first; then gen all .o lines
    * use os.path.getmtime(file) to get epoch seconds of file modify times
    * use XOR of each time in a running total
    * save to debug/cfg.json
    * if XOR of this run is different from XOR of prev run, then gen Makefile, otherwise no changes

#### lo:

* move creation of build subdirs to makefile in init: target?

```text
cmake -S. -B./cmake-build-debug --check-build-system CMakeFiles/Makefile.cmake 0
gmake -f CMakeFiles/Makefile2 ut
cmake -S. -B./cmake-build-debug --check-build-system CMakeFiles/Makefile.cmake 0
cmake -E cmake_progress_start ./cmake-build-debug/CMakeFiles 2
gmake -f CMakeFiles/Makefile2 CMakeFiles/ut.dir/all
gmake -f CMakeFiles/ut.dir/build.make CMakeFiles/ut.dir/depend
cd ./cmake-build-debug 
cmake -E cmake_depends "Unix Makefiles" . . ./cmake-build-debug ./cmake-build-debug ./cmake-build-debug/CMakeFiles/ut.dir/DependInfo.cmake --color=
gmake  -f CMakeFiles/ut.dir/build.make CMakeFiles/ut.dir/build
[ 50%] Building CXX object CMakeFiles/ut.dir/ut/ut_test1.cpp.o
c++   -g -fdiagnostics-color=always -g -fprofile-arcs -ftest-coverage -DGTEST_HAS_PTHREAD=1 -std=gnu++20 -MD -MT CMakeFiles/ut.dir/ut/ut_test1.cpp.o -MF CMakeFiles/ut.dir/ut/ut_test1.cpp.o.d -o CMakeFiles/ut.dir/ut/ut_test1.cpp.o -c ./ut/ut_test1.cpp
[100%] Linking CXX executable ut
cmake -E cmake_link_script CMakeFiles/ut.dir/link.txt --verbose=1
c++ -g CMakeFiles/ut.dir/ut/ut_test1.cpp.o -o ut  /usr/lib/x86_64-linux-gnu/libgtest.a -lpthread -lgcov 
cmake -E cmake_progress_start ./cmake-build-debug/CMakeFiles 0
```