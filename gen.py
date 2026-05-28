import sys

from src.pyalamake import alamake

# -------------------
# this script generates a set of targets that test most of pyalamake.
# Run ./do_ut_alamake to see the coverage; see out/coverage/index.html for the report
# currently it is 87% coverage
# most of the remaining uncovered lines are:
#   * from osal, i.e. lines for other OS
#   * error lines, excps, etc. i.e. not the happy path

## used for doc reports
doc_lines = {}


# -------------------
## used to generate a list of functions in the targets used in this script
# used to help complete api.md
def gen_doc(obj):
    import inspect

    cls = obj.__class__
    clazz = cls.__name__
    if clazz in doc_lines:
        return

    doc_lines[clazz] = []
    members = inspect.getmembers(cls)
    for name, data in members:
        if name.startswith('_'):
            continue

        if isinstance(data, property):
            doc_lines[clazz].append(f'   [p] {name}')
        elif inspect.isroutine(data):
            try:
                signature = str(inspect.signature(data))
                signature = signature.replace('(self)', '()')
                signature = signature.replace('(self, ', '(')
                doc_lines[clazz].append(f'   [m] {name}{signature}')
            except ValueError:
                doc_lines[clazz].append(f'   [m] {name}(...)')


# -------------------
## report all functions
def report_doc():
    sys.stdout.flush()
    alamake.log.raw('')
    alamake.log.raw('-------------------')
    for clazz, lines in sorted(doc_lines.items()):
        alamake.log.raw(f'-- public methods: {clazz}')
        for line in lines:
            alamake.log.raw(line)


# -------------------
# create an shared arduino spec to be shared with multiple arduino projects
def setup_arduino_shared():
    alamake.log.line(f'OS: {alamake.gbl.os_name}')
    sh1 = alamake.create_arduino_shared()
    gen_doc(sh1)
    # uncomment to show arduino boards available
    # sh1.print_board_list()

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
    gen_doc(tgt)
    # no additional directories, libs, etc. needed
    tgt.check()


# -------------------
# generate an arduino app to blink the LED
def gen_arduino_blink(sh1):
    tgt = alamake.create('blink', 'arduino', shared=sh1)
    gen_doc(tgt)
    tgt.add_sources(
        [
            'src1/blink.cpp',
            'src1/common.cpp',
        ]
    )
    tgt.add_include_directories(['src1'])
    tgt.add_library('Servo')


# -------------------
# arduino blink2; a second arduino project that has
# the same shared arduino specs as blink1
def gen_arduino_blink2(sh1):
    tgt = alamake.create('blink2', 'arduino', shared=sh1)
    gen_doc(tgt)
    tgt.add_sources(
        [
            'src2/blink.cpp',
            # 'junk1', # uncomment; should give a warning
        ]
    )
    tgt.add_include_directories(['src2'])


# -------------------
# generate a gtest app to check the Arduino Blink2 target
def gen_gtest_ard():
    tgt = alamake.create('ut', 'gtest')
    gen_doc(tgt)

    # add homebrew dirs if running on macOS
    tgt.add_homebrew()

    tgt.add_include_directories(
        [
            'src2',
            'ut/mock_arduino',
        ]
    )
    tgt.add_sources(
        [
            'ut/mock_arduino/mock_arduino.cpp',
            'ut/ut_test1.cpp',
        ]
    )

    # note: library automatically has gtest, pthread and gcovr
    # uncomment to test add_link_files()
    # tgt.add_link_files('/usr/lib/x86_64-linux-gnu/libgtest_main.a')
    tgt.add_link_libraries('gtest_main')
    tgt.add_coverage(['src2'])


# -------------------
# generate a gtest app to check the use of Cpip
def gen_gtest_cpip(log_pkg):
    tgt = alamake.create('ut_cpip', 'gtest')
    gen_doc(tgt)

    # add homebrew dirs if running on macOS
    tgt.add_homebrew()

    tgt.add_include_directories(
        [
            'src7',
        ]
    )
    tgt.add_sources(
        [
            'src7/ut_logger.cpp',
        ]
    )

    # note: library automatically has gtest, pthread and gcovr
    # uncomment to test add_link_files()
    # tgt.add_link_files('/usr/lib/x86_64-linux-gnu/libgtest_main.a')
    tgt.add_link_libraries('gtest_main')
    tgt.add_coverage(['src7'])
    tgt.add_sources(log_pkg.src)
    tgt.add_include_directories(log_pkg.include_dir)


# === C apps from here on


# -------------------
# generate a simple C app to print to stdout
def gen_c_hello():
    tgt = alamake.create('hello_c', 'c')
    gen_doc(tgt)
    tgt.add_include_directories(['src6'])
    tgt.add_sources(
        [
            'src6/hello.c',
            # 'junk2', # uncomment; should give a warning
        ]
    )
    tgt.add_include_directories(['src1'])
    alamake.log.line(f'C compiler: {tgt.compiler}')


# -------------------
# generate a sample statically linked C library
def gen_c_static_lib():
    tgt = alamake.create('c_static', 'c-lib')
    gen_doc(tgt)
    tgt.add_sources('src6/common.c')
    tgt.add_include_directories('src6')
    alamake.log.line(f'static C lib target_type: {tgt.target_type}')
    alamake.log.line(f'static C lib compiler   : {tgt.compiler}')


# --------------------
# generate a test of using a static C library
def gen_test_c_static():
    tgt = alamake.create('test_c_static', 'c')
    gen_doc(tgt)
    tgt.add_include_directories(['src6'])
    tgt.add_include_directories(['src6'])
    tgt.add_sources(
        [
            'src6/test_common.c',
        ]
    )
    tgt.add_link_directories(alamake.gbl.build_dir)
    tgt.add_link_libraries('c_static')


# -------------------
# generate a sample shared/dynamically linked C library
def gen_c_shared_lib():
    tgt = alamake.create('c_shared', 'c-lib')
    gen_doc(tgt)
    tgt.set_type('shared')
    tgt.add_sources('src6/common.c')
    alamake.log.line(f'shared C lib target_type: {tgt.target_type}')
    alamake.log.line(f'shared C lib compiler   : {tgt.compiler}')


# --------------------
# generate a test of using a shared/dynamically linked C library
def gen_test_c_shared():
    tgt = alamake.create('test_c_shared', 'c')
    gen_doc(tgt)
    tgt.add_include_directories(['src6'])
    tgt.add_include_directories(['src6'])
    tgt.add_sources(
        [
            'src6/test_common.c',
        ]
    )
    tgt.add_link_libraries('c_shared')
    tgt.add_link_directories(alamake.gbl.build_dir)


# === C++ apps from here on


# -------------------
# generate a simple C++ app to print to stdout
def gen_cpp_hello():
    tgt = alamake.create('hello', 'cpp')
    gen_doc(tgt)
    tgt.add_include_directories(['src1'])
    tgt.add_sources(
        [
            'src1/hello.cpp',
            # 'junk2', # uncomment; should give a warning
        ]
    )
    alamake.log.line(f'C++ compiler: {tgt.compiler}')


# -------------------
# generate a test app that uses the CPIP logger
def gen_cpiptest(log_pkg):
    tgt = alamake.create('cpiptest', 'cpp')
    gen_doc(tgt)
    tgt.add_include_directories(['src3'])
    tgt.add_sources(
        [
            'src3/main.cpp',
            # 'junk2', # uncomment; should give a warning
        ]
    )

    tgt.add_sources(log_pkg.src)
    tgt.add_include_directories(log_pkg.include_dir)


# -------------------
# generate a sample C++ library liblog.a
def gen_log_static_lib(log_pkg):
    tgt = alamake.create('log_static', 'cpp-lib')
    gen_doc(tgt)
    tgt.add_sources(pkg.src)
    tgt.add_include_directories(log_pkg.include_dir)
    alamake.log.line(f'static C++ lib target_type:{tgt.target_type}')
    alamake.log.line(f'static C++ lib compiler   : {tgt.compiler}')


# -------------------
# generate a test of the Log static library
def gen_log_test_static(log_pkg):
    tgt = alamake.create('log_test_static', 'cpp')
    gen_doc(tgt)
    tgt.add_include_directories(['src4'])
    tgt.add_include_directories(log_pkg.include_dir)
    tgt.add_sources(
        [
            'src4/main.cpp',
        ]
    )
    tgt.add_link_directories(alamake.gbl.build_dir)
    tgt.add_link_libraries('log_static')


# -------------------
# generate a sample C++ shared library log.so
def gen_log_shared_lib(log_pkg):
    log_lib = alamake.create('log_shared', 'cpp-lib')
    gen_doc(log_lib)
    log_lib.set_type('shared')
    log_lib.add_sources(pkg.src)
    log_lib.add_include_directories(log_pkg.include_dir)
    alamake.log.line(f'shared C++ lib target_type:{log_lib.target_type}')
    alamake.log.line(f'shared C++ lib compiler   : {log_lib.compiler}')


# -------------------
# generate a test of the Log static library
def gen_log_test_shared(log_pkg):
    tgt = alamake.create('log_test_shared', 'cpp')
    gen_doc(tgt)
    tgt.add_include_directories(['src4'])
    tgt.add_include_directories(log_pkg.include_dir)
    tgt.add_sources(
        [
            'src4/main.cpp',
        ]
    )
    tgt.add_link_libraries('log_shared')
    # NOTE: no log_pkg.src here! Otherwise, the logger functions are compiled/linked in.
    tgt.add_link_directories(alamake.gbl.build_dir)


# -------------------
# generate SWIG examples for Python
def gen_swig_python():
    # TODO currently fails under msys2/windows
    tgt = alamake.create('py_example', 'swig')
    gen_doc(tgt)
    tgt.engine('python')
    tgt.set_cpp()  # gens .cpp
    tgt.add_sources(
        [
            'src5/example.i',
        ]
    )

    # gen .so
    tgt = alamake.create('swig_py_test', 'cpp-lib')
    gen_doc(tgt)
    tgt.set_type('shared')
    tgt.add_sources(['debug/py_example-dir/src5/example.i.cpp'])
    tgt.add_include_directories(alamake.osal.vfox_python_includes)
    tgt.add_link_directories(alamake.osal.vfox_python_link_dirs)
    tgt.add_link_libraries(alamake.osal.vfox_python_libs)

    # nothing extra needed for ubuntu
    if alamake.gbl.os_name == 'macos':
        tgt.add_link_libraries(alamake.osal.vfox_python_libs)
    # elif alamake.gbl.os_name == 'msys2':
    #     tgt.add_link_options('-static-libgcc')
    #     tgt.add_link_options('-static-libstdc++')
    #     tgt.add_link_options('-Wl,-Bstatic -lwinpthread -Wl,-Bdynamic')

    #     tgt.add_link_directories(alamake.osal.python_link_libs())
    #     tgt.add_link_libraries('python312')


# -------------------
# generate SWIG examples for Ruby
def gen_swig_ruby():
    # TODO currently fails under msys2/windows
    # TODO Ruby currently fails under macos
    tgt = alamake.create('rb_example', 'swig')
    gen_doc(tgt)
    tgt.engine('ruby')
    tgt.add_sources(
        [
            'src5/example.i',  # defaults to .c
        ]
    )

    # gen .so
    tgt = alamake.create('swig_rb_test', 'cpp-lib')
    gen_doc(tgt)
    tgt.set_type('shared')
    tgt.compiler = alamake.osal.cpp_compiler()
    tgt.add_sources(
        [
            'debug/rb_example-dir/src5/example.i.c'  # defaults to .c
        ]
    )
    tgt.add_include_directories(alamake.osal.vfox_ruby_includes)
    tgt.add_link_directories(alamake.osal.vfox_ruby_link_dirs)
    tgt.add_link_libraries(alamake.osal.vfox_ruby_libs)

    # nothing extra needed for ubuntu
    if alamake.gbl.os_name == 'macos':
        tgt.set_type('bundle')  # override 'shared'
        tgt.add_link_options(
            [
                '-undefined',  # to ensure the link works
                'dynamic_lookup',  # to ensure the link works
            ]
        )
        tgt.add_compile_options(
            [
                '-Wno-deprecated-declarations',  # SWIG generates code that is deprecated in Ruby 3.4
                '-Wno-attribute-warning',  # using older Ruby structures
            ]
        )

    elif alamake.gbl.os_name == 'msys2':
        tgt.add_compile_options(
            [
                '-Wno-deprecated-declarations',  # SWIG generates code that is deprecated in Ruby 3.4
            ]
        )
    #     tgt.add_link_libraries(alamake.osal.ruby_link_libs())
    #     # TODO convert to ucrt64 g++?
    #     tgt.add_compile_options('-lucrt -lmsvcrt-os')


# -------------------
# generate SWIG examples for Node/Javascript
def gen_swig_node():
    # TODO currently fails under msys2/windows
    # TODO currently fails under macos
    # TODO currently fails under ubuntu
    tgt = alamake.create('js_example', 'swig')
    gen_doc(tgt)
    tgt.engine('napi')  # others: v8, jsc, node
    tgt.set_cpp()
    tgt.add_sources(
        [
            'src5/example.i',
        ]
    )
    # gen .so
    tgt = alamake.create('swig_js_test', 'cpp-lib')
    gen_doc(tgt)
    tgt.set_type('shared')
    tgt.compiler = alamake.osal.cpp_compiler()
    tgt.add_sources(['debug/js_example-dir/src5/example.i.cpp'])
    tgt.add_include_directories(alamake.osal.vfox_nodejs_includes)
    tgt.add_include_directories('./node_modules/node-addon-api')
    tgt.add_link_directories(alamake.osal.vfox_nodejs_link_dirs)
    tgt.add_link_libraries(alamake.osal.vfox_nodejs_libs)

    tgt.add_compile_options(
        [
            '-DBUILDING_NODE_EXTENSION',
            '-DNODE_ADDON_API_DISABLE_CPP_EXCEPTIONS',
        ]
    )
    if alamake.gbl.os_name == 'ubuntu':
        tgt.add_link_options(['-rdynamic'])
    elif alamake.gbl.os_name == 'macos':
        tgt.set_type('bundle')  # override 'shared'
        tgt.add_link_options(['-undefined', 'dynamic_lookup'])
    elif alamake.gbl.os_name == 'msy2':
        tgt.add_link_options(['-rdynamic'])


# -------------------
# generate Manual example
def gen_manual():
    tgt = alamake.create('man1', 'manual')
    gen_doc(tgt)
    tgt.add_command('@echo "line1 - sample command line"')
    tgt.add_command('@echo "line2 - sample command line"')
    tgt.set_help('run sample manual commands')
    tgt.add_dependency('log_static')
    # tgt.add_dependency('log_shared') # uncomment for additional testing


# -------------------
def check_bad_paths():
    pass
    # TODO needed?
    # rc = 0
    # alamake.log.raw('')
    # alamake.log.start('double-checking Makefiles for path errors')
    # for path in ['Makefile.msys2', 'Makefile.macos', 'Makefile.ubuntu']:
    #     alamake.log.highlight(f'Checking {path}')
    #     with open(path, 'r', encoding='utf-8') as fp:
    #         for line_number, line in enumerate(fp, 1):
    #             if ' /y/' in line or ' /c/' in line or ' /os_home/' in line:
    #                 rc += 1
    #                 alamake.log.output(line_number, line.strip())
    # alamake.log.check(rc == 0, f'Found {rc} bad lines')
    # # uncomment to debug
    # # rc = 1
    # if rc > 0:
    #     alamake.abort('found errors in lines')

    # alamake.log.raw('')


# -------------------
# ---- mainline

# uncomment to check CLI
# tgt = alamake.create('bad1', 'bad_type')

alamake.log.start(f'running pyalamake: {alamake.version}')
alamake.cfg_quiet_clean(True)
alamake.cfg_gen_compile_commands(False)

pkg = alamake.find_package('cpip.logger')
# uncomment to debug
# alamake.log.dbg(f'pkg.include_dir: {pkg.include_dir}')
# alamake.log.dbg(f'pkg.src        : {pkg.src}')

# === arduino related
shared1 = setup_arduino_shared()
gen_arduino_core(shared1)

gen_arduino_blink(shared1)
gen_arduino_blink2(shared1)

# test the Arduino blink2 source code via GTest
gen_gtest_ard()

# === C app related
gen_c_hello()

# === C static library related
gen_c_static_lib()
gen_test_c_static()

# === C shared library related
gen_c_shared_lib()
gen_test_c_shared()

# === C++ app related
gen_cpp_hello()
gen_cpiptest(pkg)

# === C++ static library related
gen_log_static_lib(pkg)
gen_log_test_static(pkg)

# === C++ shared library related
gen_log_shared_lib(pkg)
gen_log_test_shared(pkg)

gen_gtest_cpip(pkg)

# === swig related
gen_swig_python()
gen_swig_ruby()
gen_swig_node()

# === manual related
gen_manual()

# === generate makefile for all targets
alamake.makefile()

# double-check Makefile.xxx for " /y/" or " /c/"
check_bad_paths()

# uncomment to get report of methods/properties of targets used in this script
gen_doc(alamake)
# report_doc()
