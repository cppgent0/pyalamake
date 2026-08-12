import os
import re
import subprocess

from .svc import svc


# --------------------
## Operating System Abstraction Layer; provides functions to make cross-platform behavior similar
class _MetaOsal(type):  # pylint: disable=too-many-public-methods
    ## prefix for paths with home in them
    _home = os.path.expanduser('~')
    ## gtest include paths
    _gtest_inc = []

    # === homebrew related

    # --------------------
    ## get the homebrew link libraries root directory
    #
    # @return the homebrew link lib root dir
    @classmethod
    def homebrew_link_dirs(cls):
        return []  # TODO del; '/opt/homebrew/lib'

    # --------------------
    ## get the homebrew includes root directory
    #
    # @return the homebrew includes dir
    @classmethod
    def homebrew_inc_dirs(cls):
        return [
            # TODO del;
            # '/opt/homebrew/opt/llvm/include',
            # '/opt/homebrew/opt/gcc/include/c++/15',
            # '/opt/homebrew/Cellar/gcc/15.1.0',
            # '/opt/homebrew/include',
        ]

    # === C/C++ related

    # --------------------
    ## get C++ compiler per OS
    # @return C++ compiler
    @classmethod
    def cpp_compiler(cls):
        # TODO del;
        # if svc.pyosal.os_name == 'macos':
        #     comp = 'g++-15'
        # else:
        #     comp = 'g++'
        comp = 'g++'
        return svc.gbl.mf_variables.set_get('PAM_GPP', comp)

    # --------------------
    ## get C compiler per OS
    # @return C compiler
    @classmethod
    def c_compiler(cls):
        # TODO del;
        # if svc.pyosal.os_name == 'macos':
        #     comp = 'gcc-15'
        # else:
        #     comp = 'gcc'
        comp = 'gcc'
        return svc.gbl.mf_variables.set_get('PAM_GCC', comp)

    # === arduino related

    # --------------------
    ## get the root of the arduino cores, tools, etc.
    #
    # @return the root arduino directory
    @classmethod
    def arduino_root_dir(cls):
        if svc.pyosal.os_name == 'macos':
            path = os.path.expanduser('~/Library/Arduino15')
        elif svc.pyosal.os_name == 'msys2':
            path = os.path.expanduser('~/AppData/Local/Arduino15')
            path = path.replace('\\', '/')
        else:  # ubuntu
            path = os.path.expanduser('~/.arduino15')
        # do not fix_path()
        return path

    # --------------------
    ## get the root of the arduino libraries
    #
    # @return the root arduino library directory
    @classmethod
    def arduino_library_dir(cls):
        # TODO use arduino_root_dir?
        if svc.pyosal.os_name == 'macos':
            path = os.path.expanduser('~/Library/Arduino15/libraries')
        elif svc.pyosal.os_name == 'msys2':
            path = os.path.expanduser('~/AppData/Local/Arduino15/libraries')
            path = path.replace('\\', '/')
        else:  # ubuntu
            path = os.path.expanduser('~/Arduino/libraries')
        # do not fix_path()
        return path

    # --------------------
    ## get the root of the arduino libraries
    #
    # @return the root arduino library directory
    @classmethod
    def arduino_avr_root_dir(cls):
        # TODO get these using arduinocli
        path = f'{cls.arduino_root_dir()}/packages/arduino/hardware/avr/1.8.8'
        # do not fix_path()
        return path

    # --------------------
    ## get the library directory for arduino built-in libraries e.g. Wire
    #
    # @return the arduino built-in library root directory
    @classmethod
    def arduino_builtin_root_dir(cls):
        # TODO get these using arduinocli
        path = f'{cls.arduino_avr_root_dir()}/libraries'
        # do not fix_path()
        return path

    # --------------------
    ## get the library directory for arduino core source files
    #
    # @return the arduino core's root source directory
    @classmethod
    def arduino_core_src_dir(cls):
        # TODO get these using arduinocli
        path = f'{cls.arduino_avr_root_dir()}/cores/arduino'
        # do not fix_path()
        return path

    # --------------------
    ## get the list of included directories for arduino core
    #
    # @return the list of include directories
    @classmethod
    def arduino_core_includes(cls):
        # TODO get these using arduinocli
        incs = [
            cls.arduino_core_src_dir(),
            f'{cls.arduino_avr_root_dir()}/variants/standard',
        ]
        # do not fix_path()
        return incs

    # --------------------
    ## get the directory for all tools (except avrdude)
    #
    # @return the tools directory
    @classmethod
    def arduino_tools_dir(cls):
        # TODO get this using arduinocli
        path = f'{cls.arduino_root_dir()}/packages/arduino/tools/avr-gcc/7.3.0-atmel3.6.1-arduino7/bin'
        return path

    # --------------------
    ## get the directory for avrdude.conf
    #
    # @return the avrdude directory
    @classmethod
    def avrdude_root_dir(cls):
        # TODO get this using arduinocli
        path = f'{cls.arduino_root_dir()}/packages/arduino/tools/avrdude/8.0.0-arduino1'
        # do not fix_path()
        return path

    # --------------------
    ## get the directory for avrdude.conf
    #
    # @return the avrdude directory
    @classmethod
    def avrdude_dir(cls):
        # TODO get this using arduinocli
        path = f'{cls.avrdude_root_dir()}/bin'
        # do not fix_path()
        return path

    # --------------------
    ## get the directory for avrdude.conf
    #
    # @return the avrdude directory
    @classmethod
    def avrdude_conf_dir(cls):
        # TODO get this using arduinocli
        path = f'{cls.avrdude_root_dir()}/etc'
        # do not fix_path()
        return path

    # === gtest related

    # --------------------
    ## return default gtest include directories
    #
    # @return the list of include directories
    @classmethod
    def gtest_includes(cls):
        if not cls._gtest_inc:
            # rc, lines = svc.pyosal.run_cmd(['pkg-config', '--cflags', 'gtest'], quiet=True)
            # if rc == 0 and len(lines) > 0:
            #     for line in lines:
            #         line = line.strip()
            #         svc.log.dbg(f'added gtest_include: {line}')
            #         # e.g. "-I/opt/homebrew/Cellar/googletest/1.18.0/include -DGTEST_HAS_PTHREAD=1"
            #         cls._gtest_inc.append(line)
            # else:
            if svc.pyosal.os_name == 'msys2':
                cls._gtest_inc.append('c:/msys64/mingw64/include')
            elif svc.pyosal.os_name == 'macos':
                cls._gtest_inc.append('/opt/homebrew/Cellar/googletest/1.18.0/include')

        # TODO ubuntu: sudo apt install pkg-config
        # TODO use: pkg-config --cflags gtest
        # do not fix_path()
        return cls._gtest_inc

    # --------------------
    ## return default gtest link directories
    #
    # @return the list of link directories
    @classmethod
    def gtest_link_dirs(cls):
        dirs = []
        # rc, lines = svc.pyosal.run_cmd(['pkg-config', '-libs', 'gtest'], quiet=True)
        # if rc == 0 and len(lines) > 0:
        #     for line in lines:
        #         line = line.strip()
        #         svc.log.dbg(f'added gtest_link_dir: {line}')
        #         # e.g. "-L/opt/homebrew/Cellar/googletest/1.18.0/lib -lgtest"
        #         cls._gtest_inc.append(line)
        # else:

        if svc.pyosal.os_name == 'msys2':
            # TODO use: pkg-config --libs gtest_main
            dirs.append('c:/msys64/mingw64/lib')
        elif svc.pyosal.os_name == 'macos':
            # TODO use: pkg-config --libs gtest_main
            dirs.append('/opt/homebrew/Cellar/googletest/1.18.0/lib')
        # do not fix_path()
        return dirs

    # === python related

    # --------------------
    ## return default python include directories
    #
    # @return the list of include directories
    @classmethod
    def python_includes(cls):
        svc.log.warn('@@>>@@ !DEPRECATE!: pyalamake.python_includes()')
        import sysconfig

        incs = [sysconfig.get_path('include')]
        # do not fix_path()
        return incs

    # --------------------
    ## return default link libraries needed for ruby
    #
    # @return the list of link libraries
    @classmethod
    def python_link_libs(cls):
        svc.log.warn('@@>>@@ !DEPRECATE!: pyalamake.python_link_libs()')
        import sysconfig

        if svc.pyosal.os_name == 'msys2':
            libs = [sysconfig.get_config_var('installed_base'), 'c:/msys64/mingw64/lib']
        else:
            libs = [sysconfig.get_config_var('LIBDIR')]
        # print(f"platlibdir    : {sysconfig.get_config_var('platlibdir')}")
        # print(f"installed_base: {sysconfig.get_config_var('installed_base')}")
        # print(f"platbase      : {sysconfig.get_config_var('platbase')}")
        # libs = [sysconfig.get_config_var('prefix')]

        # do not fix_path()
        return libs

    # --------------------
    ## default include path(s) for python when installed using vfox
    @property
    def vfox_python_includes(cls):
        if svc.pyosal.os_name in ['msys2']:
            return [f'{cls._home}/.vfox/cache/python/v-3.12.3/python-3.12.3/include']
        return [f'{cls._home}/.vfox/cache/python/v-3.12.3/python-3.12.3/include/python3.12']

    # --------------------
    ## default library path(s) for python when installed using vfox
    @property
    def vfox_python_link_dirs(cls):
        if svc.pyosal.os_name in ['msys2']:
            return [f'{cls._home}/.vfox/cache/python/v-3.12.3/python-3.12.3/libs']
        return [f'{cls._home}/.vfox/cache/python/v-3.12.3/python-3.12.3/lib']

    # --------------------
    ## default libraries for python when installed using vfox
    # ubuntu: not used
    # macos : needed
    # win   : needed
    @property
    def vfox_python_libs(cls):
        if svc.pyosal.os_name in ['msys2']:
            return 'python312'
        return 'python3.12'

    # === ruby related

    # --------------------
    ## return default ruby include directories
    #
    # @return the list of include directories
    @classmethod
    def ruby_includes(cls):
        svc.log.warn('@@>>@@ !DEPRECATE!: pyalamake.ruby_includes()')
        incs = [cls._get_ruby_inc1(), cls._get_ruby_inc2()]

        # do not fix_path()
        return incs

    # --------------------
    ## get include directory1 using ruby utility
    #
    # @return path
    @classmethod
    def _get_ruby_inc1(cls):
        svc.log.warn('@@>>@@ !DEPRECATE!: pyalamake.ruby_inc1()')
        cmd = ['ruby', '-rrbconfig', '-e', 'puts RbConfig::CONFIG["rubyhdrdir"]']
        result = subprocess.run(cmd, capture_output=True, text=True, check=True, shell=False)
        lines = result.stdout.strip().splitlines()
        if lines:
            inc1 = lines[0].strip()
        else:
            if svc.pyosal.os_name == 'macos':
                inc1 = '/opt/homebrew/Cellar/ruby/3.3.5/include/ruby-3.3.0'
            elif svc.pyosal.os_name == 'ubuntu':
                inc1 = '/usr/include/ruby-3.2.0'
            else:  # 'msys2'
                # TODO get from vfox
                # TODO del; check if these work in msys2
                #  C:/Ruby33-x64/include/ruby-3.3.0
                inc1 = 'unknown_inc1'
        return inc1

    # --------------------
    ## get include directory2 using ruby utility for ubuntu
    #
    # @return path
    @classmethod
    def _get_ruby_inc2(cls):
        svc.log.warn('@@>>@@ !DEPRECATE!: pyalamake.ruby_inc2()')
        cmd = ['ruby', '-rrbconfig', '-e', 'puts RbConfig::CONFIG["rubyarchhdrdir"]']
        result = subprocess.run(cmd, capture_output=True, text=True, check=True, shell=False)
        lines = result.stdout.strip().splitlines()
        if lines:
            inc2 = lines[0].strip()
        else:
            if svc.pyosal.os_name == 'macos':
                inc2 = '/opt/homebrew/Cellar/ruby/3.3.5/include/ruby-3.3.0'
            elif svc.pyosal.os_name == 'ubuntu':
                inc2 = '/usr/include/x86_64-linux-gnu/ruby-3.2.0'
            else:  # 'wini'
                inc2 = 'C:/ruby/include/ruby-3.3.0/x64-mingw-ucrt'
        return inc2

    # --------------------
    ## return default ruby link directories
    #
    # @return the list of link directories
    @classmethod
    def ruby_link_dirs(cls):
        svc.log.warn('@@>>@@ !DEPRECATE!: pyalamake.ruby_link_dirs()')
        dirs = [cls._get_ruby_lib()]

        # do not fix_path()
        return dirs

    # --------------------
    ## get link library using ruby utility
    #
    # @return link library
    @classmethod
    def _get_ruby_lib(cls):
        svc.log.warn('@@>>@@ !DEPRECATE!: pyalamake.get_ruby_lib()')
        cmd = ['ruby', '-rrbconfig', '-e', 'puts RbConfig::CONFIG["libdir"]']
        result = subprocess.run(cmd, capture_output=True, text=True, check=True, shell=False)
        lines = result.stdout.strip().splitlines()
        if lines:
            lib = lines[0].strip()
        elif svc.pyosal.os_name == 'macos':
            lib = '/opt/homebrew/Cellar/ruby/3.3.5/lib'
        elif svc.pyosal.os_name == 'msys2':
            lib = 'C:/ruby/lib'
        else:  # ubuntu
            lib = '/usr/lib'

        return lib

    # --------------------
    ## return default link libraries needed for ruby
    #
    # @return the list of link libraries
    @classmethod
    def ruby_link_libs(cls):
        svc.log.warn('@@>>@@ !DEPRECATE!: pyalamake.ruby_link_libs()')
        libs = []
        if svc.pyosal.os_name == 'msys2':
            libs.append('x64-ucrt-ruby330.dll')
        # do not fix_path()
        return libs

    # --------------------
    ## default include path(s) for ruby when installed using vfox
    @property
    def vfox_ruby_includes(cls):
        incs = []
        # these must be first:
        root_dir = f'{cls._home}/.vfox/cache/ruby/v-3.4.5/ruby-3.4.5/include/ruby-3.4.0'
        if svc.pyosal.os_name == 'ubuntu':
            incs.append(f'{root_dir}/x86_64-linux')
        elif svc.pyosal.os_name == 'macos':
            incs.append(f'{root_dir}/arm64-darwin20')
        elif svc.pyosal.os_name == 'msys2':
            incs.append(f'{root_dir}//x64-mingw-ucrt')

        incs.append(root_dir)
        return incs

    # --------------------
    ## default library path(s) for ruby when installed using vfox
    @property
    def vfox_ruby_link_dirs(cls):
        return [f'{cls._home}/.vfox/cache/ruby/v-3.4.5/ruby-3.4.5/lib']

    # --------------------
    ## default libraries for ruby when installed using vfox
    # ubuntu: not used
    # macos : needed
    # win   : needed
    @property
    def vfox_ruby_libs(cls):
        if svc.pyosal.os_name == 'msys2':
            return 'x64-ucrt-ruby340.dll'
        if svc.pyosal.os_name == 'ubuntu':
            return 'ruby-static'
        # macos:
        return 'ruby.3.4-static'

    # === nodejs related

    # --------------------
    ## default library path(s) for nodejs when installed using vfox
    @property
    def vfox_nodejs_includes(cls):
        return [
            f'{cls._home}/.vfox/cache/nodejs/v-24.16.0/nodejs-24.16.0/include/node',
        ]

    # --------------------
    ## default library path(s) for nodejs when installed using vfox
    @property
    def vfox_nodejs_link_dirs(cls):
        return [f'{cls._home}/.vfox/cache/nodejs/v-24.16.0/nodejs-24.16.0']

    # --------------------
    ## default libraries for nodejs when installed using vfox
    # ubuntu: not used
    # macos : needed
    # win   : needed
    @property
    def vfox_nodejs_libs(cls):
        return 'node'

    # === utility functions

    # --------------------
    ## check if a path to a file exists
    # note: use this function instead of os.path.isfile otherwise it may fail on windows/msys2
    #
    # @param path   the path to fix
    # @return the fixed path
    @classmethod
    def isfile(cls, path):
        path = cls._unfix_path(path)
        return os.path.isfile(path)

    # --------------------
    ## check if a path exists
    # note: use this function instead of os.path.isdir otherwise it may fail on windows/msys2
    #
    # @param path   the path to fix
    # @return the fixed path
    @classmethod
    def isdir(cls, path):
        path = cls._unfix_path(path)
        return os.path.isdir(path)

    # --------------------
    ## run a command
    # @param cmd    (list)  the command to run
    # @return rc, output lines
    @classmethod
    def run_cmd(cls, cmd):
        svc.log.warn('@@>>@@ !DEPRECATE!: pyalamake.run_cmd()')
        result = subprocess.run(
            cmd,
            capture_output=True,  # Capture stdout and stderr
            text=True,  # Decode output as string
            check=True,
        )  # Raise error for non-zero exit codes
        # print(f'@@@ osal.run_cmd rc={result.returncode} stdout: {result.stdout.strip()}')
        return result.returncode, result.stdout.strip()

    # --------------------
    ## unfix a path
    # @param path the path to unfix
    # @return the unfixed path
    @classmethod
    def _unfix_path(cls, path):
        path = os.path.expanduser(path)
        path = svc.gbl.mf_variables.unfix_path(path)
        if svc.pyosal.os_name == 'msys2':
            # assumes there is only one character and it is for a drive letter
            # can only be done at the start of the path
            m = re.search(r'^/(.)/(.*)', path)
            if m:
                drive = m.group(1).lower()
                path = f'{drive}:/{m.group(2)}'
        path = path.replace('\\', '/')
        path = path.replace('//', '/')
        return path


# --------------------
## public metaclass for Osal
class Osal(metaclass=_MetaOsal):  # pylint: disable=too-few-public-methods
    pass
