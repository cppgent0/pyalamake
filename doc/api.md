## API documentation

The general format of the gen.py file is:

```text
import sys

from src.pyalamake import alamake

# report to the user starting to use pyalamake
alamake.log.start(f'running pyalamake: {alamake.version}')

# do some general configurations
alamake.cfg_quiet_clean(True)               # e.g. use @rm for clean up commands
alamake.cfg_gen_compile_commands(False)     # generate compile_commands.json

# generate first target
tgt = alamake.create('hello', 'cpp')
tgt.add_sources([ list of sources])
<snip>
# generate any other targets, UTs, etc for them here

# generates the Makefile with all defined targets
alamake.makefile()
```

## AlaMake class

This the main class. An instance of is defined as "alamake"

#### Common functions

* ```log``` - (property) instance of [FalconLogger](https://arrizza.com/python-falcon-logger.html)

```text
    alamake.log.start('heading line')
    alamake.log.line('line1')
    alamake.log.dbg('debug line')
```

* ```find_package(pkgname)``` - gets info about the defined package.
  Currently only supports CPIP packages and OpenGl.

  Has two fields:
    * ```src``` - returns a list of source files
    * ```include_dir``` - returns the include directory for any .h package files

```text
pkg = alamake.find_package('cpip.logger')
<snip>
some_tgt.add_sources(log_pkg.src)
some_tgt.add_include_directories(log_pkg.include_dir)
```

* create(target_name, target_type, shared=None) - creates a target

    * ```target_name``` is a string with the target name you need
    * ```target_type``` can be one of:
        * "arduino-core" - an arduino core for a specific board type
        * "arduino" - arduino app
        * "c" - a C executable
        * "c-lib" - a C shared or static library
        * "cpp" - a C++ executable
        * "cpp-lib" - a C++ shared or static library
        * "gtest" - a unit test (C/C++)
        * "manual" - a target that you define as you need
        * "swig" - a SWIG target to generate a python, ruby sources

* create_arduino_shared() - generates a common base class for arduino apps.
  The data and config for arduino apps need to be shared with the core and any other files as well.
  the shared object stores that.
  If the makefile has targets for multiple arduino boards, then each board will have it's own shared object.

```text
sh1 = alamake.create_arduino_shared()
<snip>
tgt = alamake.create('blink', 'arduino', shared=sh1)
```

* makefile(ut_path=None) - used to generate the Makefiles into the current directory.
  For CLion, the makefiles have to be in the root directory of the project.
  The ut_path is used for pyalamake unit tests so generated makefiles don't interfere with those.

* get_port(vid_pid) - check if a USB port with VID/PID is currently plugged in and available.
  e.g. this is useful for arduino development.

* osal - (property) Operating System Abstraction Layer. Holds a variety of values that are different across
  the ubuntu, macos and windows/msys2 OS.
  The following are available:
    * isfile(path) - checks if the file exists. Handles OS slash differences, makefile variables, etc.
    * isdir(path) - checks if the directory exists. Handles OS slash differences, makefile variables, etc.
    * homebrew_link_dirs() - currently unused
    * homebrew_inc_dirs() - currently unused
    * cpp_compiler() - returns the C++ compiler to use
    * c_compiler() - returns the C compiler to use
    * arduino_root_dir() - returns path to arduino-cli root directory
    * arduino_library_dir() - returns path to arduino-cli root directory to all libraries (e.g. Servo)
    * arduino_core_src_dir() - returns path to the arduino-cli source file root directory
    * arduino_tools_dir() - returns path to the arduino-cli tools root directory
    * avrdude_conf_dir() - returns path to the arduino-cli avrdude.conf file
    * gtest_includes() - returns list of additional include directories for GTest
    * gtest_link_dirs() - returns list of additional link directories for GTest
    * ruby_includes() - returns list of additional include directories for ruby
    * ruby_link_dirs() - returns list of additional link directories for ruby
    * python_includes() - returns list of additional include directories for python
    * python_link_dirs() - returns list of additional link directories for python

* gbl - (property) holds various configuration objects and settings
  The following are available:
    * build_dir : the name of the build directory, currently "debug"
    * set_build_dir(build_dir): set the build_dir value
    * os_name : a tag for the OS name: 'win', 'macos', 'ubuntu' (eventually 'rpi')
      can be used ```if alamake.gbl.os_name == 'macos': do_something_on_mac_only```
    * quiet_clean: internal use only (see cfg_quite_clean below)
    * gen_compile_commands: internal use only (see cfg_gen_compile_commands below)
    * mf_variables: internal use only
    * genned_empty_rule: internal use only

#### Less common

* abort(msg) - aborts the gen with the given message
* cfg_gen_compile_commands(val=True) - if True, generates the compile_commands.json file. (used by CLion)
* cfg_quiet_clean(val=True) - if True, then clean targets will not print the command as it executes
* is_ubuntu - (property) is True if running on Ubuntu
* is_macos - (property) is True if running on macos
* is_win - (property) is True if running on windows/msys2. Future enhancement: add ability to run under Powershell.
* is_rpi - (property) is True if running on macos (currently not tested/used!)
* version - (property) returns pyalamake version string
* ut_svc - (property) internal use only for pyalamake unit tests

## Common target functions

These are public but are for internal use only. DO NOT USE. (They will be made private)

* create(targets, target_name)
* [m] gen_target()
* [m] add_rule(rule)
* [m] add_clean(pattern)
* [m] gen_clean()
* [p] rules
* [p] clean
* [p] help
* [p] lines

## Common compilable target functions

#### Common functions

* add_sources(str or list) - add 1 or more paths to source files to the current list
* add_include_directories(str or list) - add 1 or more include directory paths to the current list
* add_compile_options(str or list) - add 1 or more compiler options to the current list
* add_link_options(str or list) - add 1 or more linker options to the current list
* add_link_libraries(str or list) - add 1 or more link libraries to the current list
* add_link_files(str or list) - add 1 or more path to files to link to the current list
* add_link_directories(str or list) - add 1 or more paths to link directories to the current list

#### Less Common

* sources - (property) returns the current list of sources for this target
* include_directories - (property) returns the current list of include directories for this target
* compile_options - (property) returns the current list of compile options for this target
* link_options - (property) returns the current list of link options for this target
* link_libraries -(property) returns the current list of link libraries for this target
* link files - (property) returns the current list of link files for this target
* link_directories - (property) returns the current list of link directories for this target

* target - (property) returns the name of the target
* target_type - (property) returns the target type e.g. 'cpp', 'c', etc.
* add_homebrew() - (macos only) adds homebrew via add_link_directories and add_include_directories.

## C/C++ app targets

For an example of the 'cpp' target,
see ```gen.py``` in [devcpp-app-template](https://arrizza.com/devcpp-app-template.html)

see local ```gen.py``` for C apps ('hello_c') or C++ apps ('hello')

```text
# create the target
tgt = alamake.create('hello', 'cpp')

# add source files to it
tgt.add_sources([
    'src1/hello.cpp',
])

# name the include directory
tgt.add_include_directories(['src1'])
```

To run it:

```text
rm -rf debug         # for test purposes

make hello           # build the executable
make hello-run       # run it using make
# typical output
From C++: Hello World! (from v0.0.1)
arg[0] debug/hello

debug/hello a b c    # run it
# typical output
From C++: Hello a! (from v0.0.1)
arg[0] debug/hello
arg[1] a
arg[2] b
arg[3] c
```

#### Common functions

* create(target name, 'c') - create a C target
* create(target name, 'cpp') - create a C++ target
* compiler - the C or C++ compiler to use
* see "Common compilable target functions" above

#### Less Common

* check() - runs some basic checks e.g. do source files exist, paths to directories, etc.

## Gtest unit test apps

Generates a gtest compatible unit test runner.

For an example of the 'gtest' target,
see ```gen.py``` in [devcpp-app-template](https://arrizza.com/devcpp-app-template.html)
or see the local ```gen.py``` function "gen_test_ard,
for an example of cross-compiling an arduino app to unit test it.

```text
ut = alamake.create('ut', 'gtest')

# add homebrew dirs if running on macOS
ut.add_homebrew()

ut.add_include_directories([
    'src',
])
ut.add_sources([
    'src/app.cpp',
    'src/svc.cpp',
    'src/cfg.cpp',
    'ut/ut_test1.cpp',
])
ut.add_link_libraries('gtest_main')
ut.add_coverage(['src'])
```

#### Common functions

* add_link_libraries('gtest_main') - adds the default gtest main library
* add_coverage(str or list) - add 1 or more paths to directories to generate coverage for.
  Other files, even if compiled in, are not included in the coverage report.
* see "Common compilable target functions" above

#### Less Common

* check() - runs some basic checks e.g. do source files exist, paths to directories, etc.

## C/C++ static and shared libraries

Generates a shared (.so/.dll) or static (.a) library.
The local ```gen.py``` shows several examples
('c_static', 'c_shared', 'log_static', 'log_shared', the SWIG targets)

```text
tgt = alamake.create('c_shared', 'c-lib')
tgt.set_type('shared')
tgt.add_sources('src6/common.c')
alamake.log.line(f'shared C lib target_type: {tgt.target_type}')
alamake.log.line(f'shared C lib compiler   : {tgt.compiler}')
```

#### Common functions

* create(tgt name, 'c-lib') - for C libraries
* create(tgt name, 'cpp-lib') - for C++ libraries
* set_type('static') - (default) generates a static library (.a)
* set_type('shared') - generates a shared library (.so/.dll)
* see "Common compilable target functions" above

#### Less Common

* check() - runs some basic checks e.g. do source files exist, paths to directories, etc.
* lib_type - (property) returns the library type ('static' or 'shared')

## Packages

Both the C and C++ App targets can include a package.
A package is include files and either source files or pre-compiled libraries.

Currently only these packages are recognized:

* CPIP - see [CPIP](https://arrizza.com/web-cpip.html)
* OpenGL - see ```src/pyalamake/package_opengl.py```

An example of CPIP:

```text
# === cpip
pkg = alamake.find_package('cpip.logger')

# === C++ tgt
tgt = alamake.create('devcpp-app-template', 'cpp')
tgt.add_sources([
    'src/app.cpp',
    'src/cfg.cpp',
    'src/svc.cpp',
    'src/main.cpp',
])
tgt.add_include_directories(['src'])
tgt.add_sources(pkg.src)
tgt.add_include_directories(pkg.include_dir)
```

For an example of OpenGL see [jxLife app](https://arrizza.com/jxlife.html):

```text
# === packages
opengl = alamake.find_package('opengl')
tgt = alamake.create('jxlife', 'cpp')
tgt.add_sources([
    'src/Animal.cpp',
    'src/App.cpp',
    'src/Cell.cpp',
    'src/EnvironmentInfo.cpp',
    'src/Grid.cpp',
    'src/IntParam.cpp',

    'src/main.cpp',
])
tgt.add_compile_options('-O3')
tgt.add_include_directories(['src'])
tgt.add_link_libraries('pthread')
tgt.add_include_directories(opengl.include_dir)
tgt.add_link_libraries(opengl.link_libs)
```

#### Common functions

* find_package('cpip.xx') - returns a struct with info about the 'xx' package
    * include_dir - (property) the include directory
    * src - (property) list of source files to compile

* find_package('opengl') - returns a struct with info about OpenGL:
    * include_dir - (property) the include directory
    * link_libs - (property) list of link libraries

## Manual targets

Generates a list of commands to invoke.
The local ```gen.py``` has 'man1' as an example.

```text
tgt = alamake.create('man1', 'manual')
tgt.add_command('@echo "line1 - sample command line"')
tgt.add_command('@echo "line2 - sample command line"')
tgt.set_help('run sample manual commands')
tgt.add_dependency('log_static')
```

#### Common functions

* create(tgt name, 'manual') - to create a target
* add_command(cmd) - add a command
* add_dependency(deps) - a list of rule names that are dependencies
* set_help(desc) - set description for this target; used in ```make help```

#### Less Common

* check() - callable, but currently does no checks

## SWIG target

Uses SWIG to generate C++ code that can then be compiled into a library and used in
python or ruby.

The local ```gen.py``` has 'py_example', 'rb_example' and 'js_example' examples.
These all take the same SWIG ```.i``` file to generate the appropriate .cpp or .c
source files.

```text
tgt = alamake.create('py_example', 'swig')
tgt.engine('python')
tgt.set_cpp()  # gens .cpp
tgt.add_sources([
    'src5/example.i',
])
```

For a full example showing how to also create the python or ruby library,
see gen_swig_python() and gen_swig_ruby().

For python module:

```text
rm -rf debug         # for test purposes
make py_example                   # gen the .cpp file from SWIG .i
make swig_py_test                 # gen the .so file and example.py file
mkdir -p debug/pydir              # create temp directory for python module
cp debug/libswig_py_test.so   debug/pydir/_example.so           # move the .so module 
cp debug/py_example-dir/src5/example.py debug/pydir/example.py  # move the SWIG genned example.py 
touch debug/pydir/__init__.py     # make it into a python package/module 
python3 auto_test.py              # import and run it from a python script

# typical output
     Python Arch: 64bit
     Struct Arch: 64-bit
     python foo_int:    2
     python foo_double: 3.0
     python sum:        5.0
```

Similar, but simpler, for ruby module:

```text
rm -rf debug         # for test purposes
make rb_example                   # gen the .cpp file from SWIG .i
make swig_rb_test                 # gen the .so file and example.py file
mkdir -p debug/rbdir              # create temp directory for ruby module
cp debug/libswig_rb_test.so debug/rbdir/example.so    # move the .so module
ruby auto_test.rb                 # require and run it from a ruby script

# typical output
     ruby foo_int:    2
     ruby foo_double: 3.0
     ruby sum:        5.0
```

These functions only apply to SWIG generation

#### Common functions

* create(tgt name, 'swig') - for swig gen targets
* engine(arg) - sets the SWIG engine, use one of these:
    * python => SWIG "-python"
    * ruby => SWIG "-ruby"
    * jsc => SWIG "-javascript -jsc"
    * v8 => SWIG "-javascript -v8"
    * node => SWIG "-javascript -node"
    * napi => SWIG "-javascript -napi"
* set_cpp() - generates C++ source files; default is C source files

#### Less Common

* check() - runs some basic checks e.g. do source files exist, paths to directories, etc.
* opts(opts) - sets additional SWIG opts

## Arduino Shared config

Generating an uploadable Arduino binary requires 3 steps:

* generate an arduino shared configuration (not a target!)
* generate an arduino Core using the shared configuration
* generate an arduino ELF file using the shared configuration

See [Arduino projects](https://arrizza.com/arduino.html) for a variety of these.

See the local ```gen.py``` function setup_arduino_shared()
for creating and configuring an arduino shared config

```text
sh1 = alamake.create_arduino_shared()
# sh1.print_board_list()    # uncomment to show available board ids
# set the Arduino Board ID
sh1.set_boardid('nano-atmega328old')

# set port automatically;
port = alamake.get_port('1A86:7523')
sh1.set_avrdude_port(port)
```

#### Common functions

* create_arduino_shared() - returns a default arduino shared
* set_boardid(boardid) - sets the board id to use.
  use print_board_list() to see available board ids.
* set_avrdude_port(port) - the USB/UART port to use for uploading to an arduino

#### Less Common

* print_board_list() - shows list of acceptable board ids
* check() - runs some basic checks e.g. do source files exist, paths to directories, etc.
* ar - (property) the path to the AVR archiver to use
* cc - (property) the path to the AVR C compiler to use
* cpp - (property) the path to the AVR C++ compiler to use
* obj_copy - (property) the AVR objcopy tool
* avrdude_dir - (property) the path to the avrdude tool
* core_includes - (property) list of include directories for the core
* library_root- (property) the path to where the libraries files are held (e.g. Servo)

## Arduino Core target

Once the shared config is created, then an Arduino Core library is needed
to provide any core arduino function calls e.g. digitalWrite().

```text
    sh1 = alamake.create_arduino_shared()
    # <snip>
    tgt = alamake.create('core', 'arduino-core', shared=sh1)
    tgt.check()
```

See ```gen_3cores.py``` for an example of how to do multiple cores at once.
This is to create ELFs for multiple, different Arduino boards.

#### Common functions

* create(tgt name, 'arduino-core', shared=sh_object) - to create a core target

#### Less Common

* check() - runs some basic checks e.g. do source files exist, paths to directories, etc.

## Arduino target

Once the shared config and core library are created, then an Arduino target
can be compiled.

See [Arduino projects](https://arrizza.com/arduino.html) for a variety of these.

See the local ```gen.py``` function ```gen_arduino_blink()``` or ```gen_arduino_blink2()```
for creating uploadable arduino ELF binaries.

```text
tgt = alamake.create('blink', 'arduino', shared=sh1)
tgt.add_sources([
    'src1/blink.cpp',
    'src1/common.cpp',
])
tgt.add_include_directories(['src1'])
```

Use tgt-upload to upload to the arduino

```text
rm -rf debug          # for test purposes
make blink            # create the ELF
make blink-upload     # upload it to the arduino
```

#### Common functions

* create(tgt name, 'arduino', shared=sh_object) - to create a target
* see "Common compilable target functions" above

#### Less Common

* check() - runs some basic checks e.g. do source files exist, paths to directories, etc.
