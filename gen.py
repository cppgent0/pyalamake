from pyalamake import alamake

sh1 = alamake.create_arduino_shared()
# where the Arduino IDE saves it's libraries
if not alamake.is_macos:
    sh1.set_library_root('~/Library/Arduino15/libraries')
else:  # ubuntu
    sh1.set_library_root('~/Arduino/libraries')

sh1.set_boardid('nano-atmega328old')
# sh1.set_boardid('uno')
# sh1.set_boardid('megaadk')
if alamake.is_macos:
    # for now only handle atmega328old
    sh1.set_avrdude_port('/dev/tty.usbserial-113240')
else:  # unbuntu
    if sh1.boardid in ['uno', 'megaadk']:
        sh1.set_avrdude_port('/dev/ttyACM0')
    else:
        sh1.set_avrdude_port('/dev/ttyUSB0')
# at this point sh1 is only missing core related settings

# === arduino core
core = alamake.create('core', 'arduino-core', shared=sh1)
# no additional directories, libs, etc. needed
core.check()

# === arduino blink
blink = alamake.create('blink', 'arduino', shared=sh1)
blink.add_sources([
    'src/blink.cpp',
    'src/common.cpp',
])
blink.add_include_directories(['src'])
blink.add_library('Servo')

# === arduino blink2
blink2 = alamake.create('blink2', 'arduino', shared=sh1)
blink2.add_sources([
    'src2/blink.cpp',
    # 'junk1', # uncomment; should give a warning
])
blink2.add_include_directories(['src2'])

# === hello
hello = alamake.create('hello', 'cpp')
hello.add_include_directories(['src'])
hello.add_sources([
    'src/hello.cpp',
    # 'junk2', # uncomment; should give a warning
])

# === cpip
pkg = alamake.find_package('cpip.logger')
# uncomment to debug
# alamake.ut_svc.log.dbg(f'pkg.include_dir: {pkg.include_dir}')
# alamake.ut_svc.log.dbg(f'pkg.src        : {pkg.src}')

cpiptest = alamake.create('cpiptest', 'cpp')
cpiptest.add_include_directories(['src3'])
cpiptest.add_sources([
    'src3/main.cpp',
    # 'junk2', # uncomment; should give a warning
])

cpiptest.add_sources(pkg.src)
cpiptest.add_include_directories(pkg.include_dir)

# === gtest
ut = alamake.create('ut', 'gtest')

# add homebrew dirs if running on macOS
ut.add_homebrew()

ut.add_include_directories([
    'src2',
    'ut/mock_arduino',
])
ut.add_sources([
    'ut/mock_arduino/mock_arduino.cpp',
    'ut/ut_test1.cpp',
])

# note: library automatically has gtest, pthread and gcovr
# uncomment to test add_link_files()
# ut.add_link_files('/usr/lib/x86_64-linux-gnu/libgtest_main.a')
ut.add_link_libraries('gtest_main')
ut.add_coverage(['src2'])

# === generate makefile for all targets
alamake.makefile()
