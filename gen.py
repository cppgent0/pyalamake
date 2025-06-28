import sys

from src.pyalamake import alamake


# -------------------
# create an shared arduino spec to be shared with multiple arduino projects
def setup_arduino_shared():
    alamake.log.line(f'OS: {alamake.gbl.os_name}')
    sh1 = alamake.create_arduino_shared()
    # where the Arduino IDE saves it's libraries
    if alamake.is_macos:
        sh1.set_library_root('~/Library/Arduino15/libraries')
    elif alamake.is_win:
        sh1.set_library_root('~/Arduino/libraries')
    else:  # ubuntu
        sh1.set_library_root('~/Arduino/libraries')

    # set the Arduino Board ID
    sh1.set_boardid('nano-atmega328old')
    # sh1.set_boardid('uno')
    # sh1.set_boardid('megaadk')

    # set port automatically;
    # requires the same USB port across all OS and all in caps
    port = alamake.get_port('1A86:7523')
    if not port:
        sys.exit(1)
    # otherwise, set port manually
    # if alamake.is_macos:
    #     # for now only handle atmega328old
    #     port = '/dev/tty.usbserial-113240'
    # elif alamake.is_win:
    #     port = 'COM3'
    # else:  # ubuntu
    #     if sh1.boardid in ['uno', 'megaadk']:
    #         port = '/dev/ttyACM0'
    #     else:
    #         port = '/dev/ttyUSB0'
    sh1.set_avrdude_port(port)

    # at this point sh1 is only missing core related settings
    return sh1


# -------------------
# generate an arduino core library;
# use the same shared arduino spec
def gen_arduino_core(sh1):
    # === arduino core
    tgt = alamake.create('core', 'arduino-core', shared=sh1)
    # no additional directories, libs, etc. needed
    tgt.check()


# -------------------
# generate an arduino app to blink the LED
def gen_arduino_blink(sh1):
    tgt = alamake.create('blink', 'arduino', shared=sh1)
    tgt.add_sources([
        'src1/blink.cpp',
        'src1/common.cpp',
    ])
    tgt.add_include_directories(['src1'])
    tgt.add_library('Servo')


# -------------------
# arduino blink2; a second arduino project that has
# the same shared arduino specs as blink1
def gen_arduino_blink2(sh1):
    tgt = alamake.create('blink2', 'arduino', shared=sh1)
    tgt.add_sources([
        'src2/blink.cpp',
        # 'junk1', # uncomment; should give a warning
    ])
    tgt.add_include_directories(['src2'])


# -------------------
# generate a gtest app to check the Arduino Blink2 target
def gen_gtest():
    tgt = alamake.create('ut', 'gtest')

    # add homebrew dirs if running on macOS
    tgt.add_homebrew()

    tgt.add_include_directories([
        'src2',
        'ut/mock_arduino',
    ])
    tgt.add_sources([
        'ut/mock_arduino/mock_arduino.cpp',
        'ut/ut_test1.cpp',
    ])

    # note: library automatically has gtest, pthread and gcovr
    # uncomment to test add_link_files()
    # tgt.add_link_files('/usr/lib/x86_64-linux-gnu/libgtest_main.a')
    tgt.add_link_libraries('gtest_main')
    tgt.add_coverage(['src2'])


# === C/C++ apps from here on

# -------------------
# generate a simple C++ app to print to stdout
def gen_hello():
    tgt = alamake.create('hello', 'cpp')
    tgt.add_include_directories(['src1'])
    tgt.add_sources([
        'src1/hello.cpp',
        # 'junk2', # uncomment; should give a warning
    ])


# -------------------
# generate a test app that uses the CPIP logger
def gen_cpiptest(log_pkg):
    tgt = alamake.create('cpiptest', 'cpp')
    tgt.add_include_directories(['src3'])
    tgt.add_sources([
        'src3/main.cpp',
        # 'junk2', # uncomment; should give a warning
    ])

    tgt.add_sources(log_pkg.src)
    tgt.add_include_directories(log_pkg.include_dir)


# -------------------
# generate a sample C++ library liblog.a
def gen_log_static_lib(log_pkg):
    tgt = alamake.create('log_static', 'cpp-lib')
    tgt.add_sources(pkg.src)
    tgt.add_include_directories(log_pkg.include_dir)


# -------------------
# generate a test of the Log static library
def gen_log_test_static(log_pkg):
    tgt = alamake.create('log_test_static', 'cpp')
    tgt.add_include_directories(['src4'])
    tgt.add_include_directories(log_pkg.include_dir)
    tgt.add_sources([
        'src4/main.cpp',
    ])
    tgt.add_link_directories(alamake.gbl.build_dir)
    tgt.add_link_libraries('log_static')


# -------------------
# generate a sample C++ shared library log.so
def gen_log_shared_lib(log_pkg):
    log_lib = alamake.create('log_shared', 'cpp-lib')
    log_lib.set_type('shared')
    log_lib.add_sources(pkg.src)
    log_lib.add_include_directories(log_pkg.include_dir)


# -------------------
# generate a test of the Log static library
def gen_log_test_shared(log_pkg):
    tgt = alamake.create('log_test_shared', 'cpp')
    tgt.add_include_directories(['src4'])
    tgt.add_include_directories(log_pkg.include_dir)
    tgt.add_sources([
        'src4/main.cpp',
    ])
    tgt.add_link_libraries('log_shared')
    # NOTE: no log_pkg.src here! Otherwise, the logger functions are compiled/linked in.
    tgt.add_link_directories(alamake.gbl.build_dir)


# -------------------
# generate SWIG examples
def gen_swig():
    # --- ruby
    tgt = alamake.create('rb_example', 'swig')
    tgt.engine('ruby')
    tgt.add_sources([
        'src5/example.i',  # defaults to .c
    ])
    # gen .so
    tgt = alamake.create('swig_rb_test', 'cpp-lib')
    tgt.set_type('shared')
    tgt.compiler = 'g++'
    tgt.add_sources([
        'debug/rb_example-dir/src5/example.i.c'  # defaults to .c
    ])
    tgt.add_include_directories(alamake.osal.ruby_includes())
    tgt.add_link_directories(alamake.osal.ruby_link_dirs())
    # TODO needed in macos
    # if alamake.gbl.os_name == 'macos':
    #    # import sysconfig
    #    # ruby_lib_dir = sysconfig.get_config_var('LIBDIR')
    #    # ruby_link_name = sysconfig.get_config_var('LIBRUBY_SO').replace('lib', '').replace('.dylib', '')
    #    # # Ensure these point to your asdf-managed Ruby 3.3.5
    #    ruby_link_name = 'ruby.3.3'
    #    print(f"Ruby Lib Dir: {alamake.osal.ruby_link_dirs()}")
    #    print(f"Ruby Link Name: {ruby_link_name}")
    #    #  -Wl,-rpath,$(RUBY_LIB_DIR)
    #    tgt.add_link_options(f'-Wl,-rpath,{alamake.osal.ruby_link_dirs()[0]}')
    #    tgt.add_link_libraries(alamake.osal.ruby_link_libs())
    #    tgt.add_link_libraries(ruby_link_name)

    # --- python
    tgt = alamake.create('py_example', 'swig')
    tgt.engine('python')
    tgt.set_cpp()  # gens .cpp
    tgt.add_sources([
        'src5/example.i',
    ])
    # gen .so
    tgt = alamake.create('swig_py_test', 'cpp-lib')
    tgt.set_type('shared')
    tgt.add_sources([
        'debug/py_example-dir/src5/example.i.cpp'
    ])
    tgt.add_include_directories(alamake.osal.python_includes())
    # TODO needed in macos
    # if alamake.gbl.os_name == 'macos':
    #    tgt.add_link_directories(alamake.osal.python_link_libs())
    #    tgt.add_link_libraries('python3.12')

    # --- javascript/napi
    tgt = alamake.create('js_example', 'swig')
    tgt.engine('napi')  # others: v8, jsc, node
    tgt.set_cpp()
    tgt.add_sources([
        'src5/example.i',
    ])
    # gen .so
    # TODO currently fails; because of unknown napi.h file
    # tgt = alamake.create('swig_js_test', 'cpp-lib')
    # tgt.set_type('shared')
    # tgt.add_sources([
    #     'debug/js_example-dir/src5/example.i.cxx'
    # ])
    # tgt.add_include_directories([
    #     '~/.node-gyp/13.0.0-nightly20190802452b393c1f/include/node'
    # ])


# -------------------
# generate Manual example
def gen_manual():
    tgt = alamake.create('man1', 'manual')
    tgt.add_command('@echo "line1 - sample command line"')
    tgt.add_command('@echo "line2 - sample command line"')
    tgt.set_help('run sample manual commands')
    tgt.add_dependency('log_static')
    # tgt.add_dependency('log_shared') # uncomment for additional testing


# -------------------
# ---- mainline

pkg = alamake.find_package('cpip.logger')
# uncomment to debug
# alamake.ut_svc.log.dbg(f'pkg.include_dir: {pkg.include_dir}')
# alamake.ut_svc.log.dbg(f'pkg.src        : {pkg.src}')

# === arduino related
shared1 = setup_arduino_shared()
gen_arduino_core(shared1)
gen_arduino_blink(shared1)
gen_arduino_blink2(shared1)

# test the Arduino blink2 source code via GTest
gen_gtest()

# === C/C++ app related
gen_hello()
gen_cpiptest(pkg)

# === C/C++ static library related
gen_log_static_lib(pkg)
gen_log_test_static(pkg)

# === C/C++ shared library related
gen_log_shared_lib(pkg)
gen_log_test_shared(pkg)

# === swig related
if not alamake.is_win:
    # TODO currently fails under msys2/windows
    # TODO Ruby currently fails under macos
    gen_swig()

# === manual related
gen_manual()

# === cfg related
# uncomment to test
# alamake.cfg_quiet_clean()

# === generate makefile for all targets
alamake.makefile()
