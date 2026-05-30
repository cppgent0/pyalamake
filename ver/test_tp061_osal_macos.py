import os
import unittest

from medver_pytest import pth

from ver.helpers import svc
from ver.helpers.helper import Helper


# -------------------
class TestTp061OsalMacos(unittest.TestCase):
    # --------------------
    @classmethod
    def setUpClass(cls):
        pth.init()
        svc.helper = Helper()
        svc.helper.init()

    # -------------------
    def setUp(self):
        svc.helper.init_each_test(self)

    # -------------------
    def tearDown(self):
        svc.helper.term_each_test()

    # --------------------
    @classmethod
    def tearDownClass(cls):
        svc.helper.term()
        pth.term()

    # --------------------
    # @pytest.mark.skip(reason='skip')
    def test_tp061_osal_macos(self):
        pth.proto.protocol('tp061', 'check osal conversions in macos')
        pth.proto.add_objective('check the OSAL functions for cross-platform behavior for macos')
        pth.proto.add_precondition('do_install has been run')

        # clean up from previous run
        svc.helper.del_build_dir()
        svc.helper.del_makefile()

        # mock being on macos
        svc.mut.gbl.os_name = 'macos'

        self._check_isfile()
        self._check_isdir()
        # self._check_fix_path() # TODO del;
        self._check_homebrew()
        self._check_compilers()
        self._check_arduino()
        self._check_gtest()
        self._check_ruby()
        self._check_python()

    # -------------------
    def _check_isfile(self):
        pth.proto.step('macos: check os.path.isfile no variables')

        if svc.pyosal.os_name != 'msys2':
            # should work ok on ubu and macos, but will fail on win

            # --- fully expanded
            path = os.path.expanduser('~/projects/cpip/cpip/logger/logger.cpp')
            pth.ver.verify_equal(True, os.path.isfile(path))
            pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

            path = os.path.expanduser('~/projects/cpip/cpip/logger/logger.cpp')
            pth.ver.verify_equal(True, os.path.isfile(path))
            pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

            # --- has tilde
            path = '~/projects/cpip/cpip/logger/logger.cpp'
            pth.ver.verify_equal(False, os.path.isfile(path))
            pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

            path = '~/projects/cpip/cpip/logger/logger.cpp'
            pth.ver.verify_equal(False, os.path.isfile(path))
            pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

        path = './README.md'
        pth.ver.verify_equal(True, os.path.isfile(path))
        pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

        if svc.pyosal.os_name != 'msys2':
            # no drive, with backslashes or forward slashes
            path = 'tools\\install\\zpm_install_extra_ubu'
            pth.ver.verify_equal(False, os.path.isfile(path))
            pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

        path = 'tools/install/zpm_install_extra_ubu'
        pth.ver.verify_equal(True, os.path.isfile(path))
        pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

    # -------------------
    def _check_isdir(self):
        pth.proto.step('macos: check os.path.isdir no variables')

        # with tilde
        path = '~/projects'
        pth.ver.verify_equal(True, os.path.isdir(os.path.expanduser(path)))
        pth.ver.verify_equal(True, svc.mut.osal.isdir(path))

        path = 'out/dir1/dir2'
        os.makedirs(path, exist_ok=True)

        path = 'out/dir1/dir2'
        pth.ver.verify_equal(True, os.path.isdir(path))
        pth.ver.verify_equal(True, svc.mut.osal.isdir(path))

        # these should work ok in windows
        exp_os_result = bool(svc.pyosal.os_name == 'msys2')
        path = 'out\\dir1\\dir2'
        pth.ver.verify_equal(exp_os_result, os.path.isdir(path))
        pth.ver.verify_equal(True, svc.mut.osal.isdir(path))

        path = 'out/dir1\\dir2'
        pth.ver.verify_equal(exp_os_result, os.path.isdir(path))
        pth.ver.verify_equal(True, svc.mut.osal.isdir(path))

        path = 'out\\dir1\\\\dir2'
        pth.ver.verify_equal(exp_os_result, os.path.isdir(path))
        pth.ver.verify_equal(True, svc.mut.osal.isdir(path))

        path = 'out\\dir1/dir2'
        pth.ver.verify_equal(exp_os_result, os.path.isdir(path))
        pth.ver.verify_equal(True, svc.mut.osal.isdir(path))

        path = 'out/dir1//dir2'
        pth.ver.verify_equal(True, os.path.isdir(path))
        pth.ver.verify_equal(True, svc.mut.osal.isdir(path))

    # TODO del;
    # # -------------------
    # def _check_fix_path(self):
    #     pth.proto.step('macos: check fix_path()')
    #
    #     # if svc.pyosal.os_name == 'msys2':
    #     #     # with full path: mix of single and double backslashes
    #     #     pth.ver.verify_equal('C:/User/bob/file1', svc.mut.osal.fix_path('C:\\User\\bob\\file1'))
    #     #     pth.ver.verify_equal('D:/User/bob/file2', svc.mut.osal.fix_path('D:\\User\\bob\\file2'))
    #     #     pth.ver.verify_equal('Y:/User/bob/file3', svc.mut.osal.fix_path('Y:\\User\\bob/file3'))
    #     #     pth.ver.verify_equal('/c/User/bob/file4', svc.mut.osal.fix_path('/c/User/bob/file4'))
    #
    #     path = 'out/dir1/dir2'
    #
    #     pth.ver.verify_equal(path, svc.mut.osal.fix_path('out\\dir1\\dir2'))
    #     pth.ver.verify_equal(path, svc.mut.osal.fix_path('out/dir1\\dir2'))
    #     pth.ver.verify_equal(path, svc.mut.osal.fix_path('out\\dir1\\\\dir2'))
    #     pth.ver.verify_equal(path, svc.mut.osal.fix_path('out\\dir1/dir2'))
    #     pth.ver.verify_equal(path, svc.mut.osal.fix_path('out/dir1//dir2'))
    #
    #     home = os.path.expanduser('~')
    #     if svc.pyosal.os_name != 'msys2':
    #         # windows doesn't use $(HOME)
    #         pth.ver.verify_equal('$(HOME)/bin/file0', svc.mut.osal.fix_path(f'{home}\\bin//file0'))
    #
    #     pth.proto.step('macos: fix_path() with prefix in the path')
    #     if svc.pyosal.os_name == 'msys2':
    #         pth.ver.verify_equal('pre/fix/c/User/bob/file1', svc.mut.osal.fix_path('pre/fix/C:\\User\\bob\\file1'))
    #         pth.ver.verify_equal('pre/fix/d/User/bob/file2', svc.mut.osal.fix_path('pre/fix/D:\\User\\bob\\file2'))
    #         pth.ver.verify_equal('pre/fix/y/User/bob/file3', svc.mut.osal.fix_path('pre/fix/Y:\\User\\bob/file3'))
    #         pth.ver.verify_equal('pre/fix/c/User/bob/file4', svc.mut.osal.fix_path('pre/fix//c/User/bob/file4'))

    # -------------------
    def _check_homebrew(self):
        pth.proto.step('macos: check homebrew functions')

        pth.ver.verify_equal([], svc.mut.osal.homebrew_link_dirs())
        pth.ver.verify_equal([], svc.mut.osal.homebrew_inc_dirs())

    # -------------------
    def _check_compilers(self):
        pth.proto.step('macos: check compiler functions')

        pth.ver.verify_equal('$(PAM_GPP)', svc.mut.osal.cpp_compiler())
        pth.ver.verify_equal('$(PAM_GCC)', svc.mut.osal.c_compiler())

    # -------------------
    def _check_arduino(self):
        pth.proto.step('macos: check arduino functions')
        if svc.pyosal.os_name in ['msys2', 'ubuntu']:
            return

        home = os.path.expanduser('~')
        pth.ver.verify_equal(f'{home}/Library/Arduino15', svc.mut.osal.arduino_root_dir())
        pth.ver.verify_equal(f'{home}/Library/Arduino15/libraries', svc.mut.osal.arduino_library_dir())
        pth.ver.verify_equal(
            f'{home}/Library/Arduino15/packages/arduino/hardware/avr/1.8.8/cores/arduino', svc.mut.osal.arduino_core_src_dir()
        )
        pth.ver.verify_equal(
            [
                f'{home}/Library/Arduino15/packages/arduino/hardware/avr/1.8.8/cores/arduino',
                f'{home}/Library/Arduino15/packages/arduino/hardware/avr/1.8.8/variants/standard',
            ],
            svc.mut.osal.arduino_core_includes(),
        )
        pth.ver.verify_equal(
            f'{home}/Library/Arduino15/packages/arduino/tools/avr-gcc/7.3.0-atmel3.6.1-arduino7/bin', svc.mut.osal.arduino_tools_dir()
        )
        pth.ver.verify_equal(f'{home}/Library/Arduino15/packages/arduino/tools/avrdude/8.0.0-arduino1/bin', svc.mut.osal.avrdude_dir())
        pth.ver.verify_equal(f'{home}/Library/Arduino15/packages/arduino/tools/avrdude/8.0.0-arduino1/etc', svc.mut.osal.avrdude_conf_dir())

    # -------------------
    def _check_gtest(self):
        pth.proto.step('macos: check gtest functions')
        if svc.pyosal.os_name in ['msys2', 'ubuntu']:
            return

        pth.ver.verify_equal(['/opt/homebrew/Cellar/googletest/1.17.0/include'], svc.mut.osal.gtest_includes())
        pth.ver.verify_equal(['/opt/homebrew/Cellar/googletest/1.17.0/lib'], svc.mut.osal.gtest_link_dirs())

    # -------------------
    def _check_ruby(self):
        pth.proto.step('macos: check ruby functions')

        if svc.pyosal.os_name == 'macos':
            home = os.path.expanduser('~')
            vfox_cache = f'{home}/.vfox/cache/ruby/v-3.4.5/ruby-3.4.5'
            # only run on actual platform
            pth.ver.verify_equal(
                [
                    f'{vfox_cache}/include/ruby-3.4.0/arm64-darwin20',
                    f'{vfox_cache}/include/ruby-3.4.0',
                ],
                svc.mut.osal.vfox_ruby_includes,
            )
            pth.ver.verify_equal([f'{vfox_cache}/lib'], svc.mut.osal.vfox_ruby_link_dirs)
            pth.ver.verify_equal([], svc.mut.osal.ruby_link_libs())

    # -------------------
    def _check_python(self):
        pth.proto.step('macos: check python functions')

        if svc.pyosal.os_name == 'macos':
            # only run on actual platform
            home = os.path.expanduser('~')
            vfox_cache = f'{home}/.vfox/cache/python/v-3.12.3/python-3.12.3'
            pth.ver.verify_equal([f'{vfox_cache}/include/python3.12'], svc.mut.osal.vfox_python_includes)
            pth.ver.verify_equal([f'{vfox_cache}/lib'], svc.mut.osal.python_link_libs())
