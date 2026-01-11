## Example gen.py

See ./gen.py for examples of how to declare the various targets.

* It is possible to pass arguments to targets:

```bash
# to pass a CLI args to hello world app
make hello-run arg1 arg2 

# Note: to use "--arg" add an initial "--"
make hello-run -- arg1 -arg2 --arg3

# Note: using "=" in the args will cause a make failure; use direct calls in that case:
debug/hello arg1=22 arg2=23
```

* Associated targets - these are "sub-targets" associated with the main target.
    * Most targets that generate files have an associated "xx-clean" target.
      this cleans up only the files that target generates
    * compilable targets (e.g arduino, C/C++) have associated "xx-build" and "xx-link"target
      these only run the compilation and link commands.
    * executable targets (C/C++ but not libraries) have an associated "xx-run" target.
      These run the executables on the current OS.
    * most targets also have an associated "xx-init". This is used to create
      build directories, etc. as needed for the other associated targets.
    * unit test targets also have:
        * "xx-cov-reset" to reset coverage information/files
        * "xx-cov" to show the current coverage.
          Open debug/xx.html in a browser for a gcov HTML report.

* Top-level targets
    * help - shows all available targets
    * all - makes all targets (but does not run them)
    * clean - invokes all other tgt-clean targets

* manual related
    * man1 - creates a target that has manually entered commands to run
      (currently just does "echo"s)

* Arduino related
    * arduino targets have an associated upload target e.g. "blink-upload"
    * core - creates an arduino core for a Nano Atmega328
      Note: no "-upload" target
    * blink - arduino sample that blinks the LED (see src1).
      should blink random times (2 - 15) and random rate (0 - 255ms)
    * blink2 - another arduino LED blinker (src2) to show that multiple arduino targets can be created.
      Should blink 2 times.
    * ut - uses Gtest and cross compiles src1 to test it

* C/C++ related
    * hello - simple C++ app (see src1)
    * hello_c - simple C app (see src6)

* CPIP related. CPIP is a set of source code I publish.
  see "logger" in [CPIP](https://arrizza.com/web-cpip.html)
  ("CPIP" is a play on the Python pip package manager i.e. pip for C/C++)
    * cpiptest - does a test of CPIP logger (see src3)
    * ut_cpip - runs GTest UTs on CPIP logger

* C/C++ shared and static libraries (see src6)
    * c_shared - creates a C .so/.dll library
    * test_c_shared - sample code to use c_shared library
    * c_static - creates a C .a library
    * test_c_static - sample code to use c_static library

* CPIP logger related (see src4)
    * log_shared - creates a shared library that wraps the CPIP logger
    * log_test_shared - sample code to test log_shared
    * log_static build - creates a static library that wraps the CPIP logger
    * log_test_static - sample code to test log_static

* SWIG related
    * py_example - generates the python compatible source from SWIG .i  (see src5)
    * swig_py_test - creates a python compatible shared library (see auto_test.py)
    * rb_example - generates the ruby compatible source from SWIG .i  (see src5)
    * swig_rb_test - creates a ruby compatible shared library (see auto_test.rb)
    * js_example - - generates the NAPI compatible source from SWIG .i  (see src5)
      Unfortunately, I have not been able to create a test of this file.

## updating gen.py

```python
from pyalamake.lib.pyalamake import alamake

# specify all components to be added to the makefile
# ... skip see below ...

# === generate makefile for all targets
alamake.makefile()

```

At this point, the Makefile should contain all targets specified

#### Arduino targets

Creating an Arduino .hex requires 3 steps:

#### 1) gen an Arduino Shared component

* holds common, shared information like boardid, serial port, etc.

#### 2) gen an Arduino Core

* use the same shared component created above
* holds the Arduino Core library compiled for the same boardid, etc.

#### 3) gen the Arduino App

* use the same shared component created above
* holds the Arduino app compiled for the same boardid etc.

A shared component and core can be used with multiple Arduino targets.

Example generation of an Arduino shared component:

```python
sh1 = alamake.create_arduino_shared()
sh1.set_boardid('nano-atmega328old')
# sh1.set_boardid('uno')
# sh1.set_boardid('megaadk')

# on Ubuntu, different boards use different serial ports 
if sh1.boardid in ['uno', 'megaadk']:
    sh1.set_avrdude_port('/dev/ttyACM0')
else:
    sh1.set_avrdude_port('/dev/ttyUSB0')

# at this point sh1 is only missing core related settings
```

Example generation of an Arduino core:

```python
# share the same component created above
core = alamake.create('core', 'arduino-core', shared=sh1)
# no additional directories, libs, etc. needed
core.check()
```

Example generation of an Arduino target:

```python
# share the same component created above
blink = alamake.create('blink', 'arduino', shared=sh1)
blink.add_sources([
    'src1/blink.cpp',
    'src1/common.cpp',
])
blink.add_include_directories(['src'])
```

#### GTest target

Example generation of a GTest target that tests an Arduino app

```python
ut = alamake.create('ut', 'gtest')

# tests the blink2.cpp (Arduino) in src2 directory
ut.add_include_directories([
    'src2',
    'ut/mock_arduino',
])

# uses a Mock Arduino library to check blink2 behavior
ut.add_sources([
    'ut/mock_arduino/mock_arduino.cpp',
    'ut/ut_test1.cpp',
])

# specify the directory(s) that should be part of the coverage report
ut.add_coverage(['src2'])

```

#### C++ targets

Example generation of a C++ target

```python
hello = alamake.create('hello', 'cpp')
hello.add_include_directories(['src'])
hello.add_sources([
    'src1/hello.cpp',
])
```
