import os
import unittest

from medver_pytest import pth

from ver.helpers import svc
from ver.helpers.helper import Helper


# -------------------
class TestTp060OsalUbu(unittest.TestCase):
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
    def test_tp060_osal_ubu(self):
        pth.proto.protocol('tp060', 'check osal conversions in Ubuntu')
        pth.proto.add_objective('check the OSAL functions for cross-platform behavior')
        pth.proto.add_precondition('do_install has been run')

        # clean up from previous run
        svc.helper.del_build_dir()
        svc.helper.del_makefile()

        # mock being on ubuntu
        svc.mut.gbl.os_name = 'ubuntu'

        self._check_isfile()
        self._check_isdir()
        # self._check_fix_path() # TODO del;
        self._check_homebrew()
        self._check_compilers()
        self._check_arduino()
        self._check_gtest()
        self._check_ruby()
        self._check_python()
        self._check_nodejs()

    # -------------------
    def _check_isfile(self):
        pth.proto.step('ubu: check os.path.isfile no variables')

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
        pth.proto.step('ubu: check os.path.isdir no variables')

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
    #     pth.proto.step('ubu: check fix_path()')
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
    #     pth.proto.step('ubu: fix_path() with prefix in the path')
    #     if svc.pyosal.os_name == 'msys2':
    #         pth.ver.verify_equal('pre/fix/c/User/bob/file1', svc.mut.osal.fix_path('pre/fix/C:\\User\\bob\\file1'))
    #         pth.ver.verify_equal('pre/fix/d/User/bob/file2', svc.mut.osal.fix_path('pre/fix/D:\\User\\bob\\file2'))
    #         pth.ver.verify_equal('pre/fix/y/User/bob/file3', svc.mut.osal.fix_path('pre/fix/Y:\\User\\bob/file3'))
    #         pth.ver.verify_equal('pre/fix/c/User/bob/file4', svc.mut.osal.fix_path('pre/fix//c/User/bob/file4'))

    # -------------------
    def _check_homebrew(self):
        pth.proto.step('ubu: check homebrew functions')

        pth.ver.verify_equal([], svc.mut.osal.homebrew_link_dirs())
        pth.ver.verify_equal([], svc.mut.osal.homebrew_inc_dirs())

    # -------------------
    def _check_compilers(self):
        pth.proto.step('ubu: check compiler functions')

        pth.ver.verify_equal('$(PAM_GPP)', svc.mut.osal.cpp_compiler())
        pth.ver.verify_equal('$(PAM_GCC)', svc.mut.osal.c_compiler())

    # -------------------
    def _check_arduino(self):
        pth.proto.step('ubu: check arduino functions')
        home = os.path.expanduser('~')
        home = home.replace('\\', '/')
        if svc.pyosal.os_name == 'macos':
            exp_root = f'{home}/Library/Arduino15'
            exp_lib_root = f'{home}/Library/Arduino15/libraries'
        elif svc.pyosal.os_name == 'msys2':
            exp_root = f'{home}/AppData/Local/Arduino15'
            exp_lib_root = f'{home}/AppData/Local/Arduino15/libraries'
        else:  # ubuntu
            exp_root = f'{home}/.arduino15'
            exp_lib_root = f'{home}/Arduino/libraries'

        pth.ver.verify_equal(exp_root, svc.mut.osal.arduino_root_dir())
        pth.ver.verify_equal(exp_lib_root, svc.mut.osal.arduino_library_dir())
        pth.ver.verify_equal(f'{exp_root}/packages/arduino/hardware/avr/1.8.8/cores/arduino', svc.mut.osal.arduino_core_src_dir())
        pth.ver.verify_equal(
            [
                f'{exp_root}/packages/arduino/hardware/avr/1.8.8/cores/arduino',
                f'{exp_root}/packages/arduino/hardware/avr/1.8.8/variants/standard',
            ],
            svc.mut.osal.arduino_core_includes(),
        )
        pth.ver.verify_equal(f'{exp_root}/packages/arduino/tools/avr-gcc/7.3.0-atmel3.6.1-arduino7/bin', svc.mut.osal.arduino_tools_dir())
        pth.ver.verify_equal(f'{exp_root}/packages/arduino/tools/avrdude/8.0.0-arduino1/bin', svc.mut.osal.avrdude_dir())
        pth.ver.verify_equal(f'{exp_root}/packages/arduino/tools/avrdude/8.0.0-arduino1/etc', svc.mut.osal.avrdude_conf_dir())

    # -------------------
    def _check_gtest(self):
        pth.proto.step('ubu: check gtest functions')
        if svc.pyosal.os_name in ['ubuntu']:
            pth.ver.verify_equal([], svc.mut.osal.gtest_includes())
            pth.ver.verify_equal([], svc.mut.osal.gtest_link_dirs())
        elif svc.pyosal.os_name in ['macos']:
            gt_root = '/opt/homebrew/Cellar/googletest/1.17.0'
            pth.ver.verify_equal([f'{gt_root}/include'], svc.mut.osal.gtest_includes())
            pth.ver.verify_equal([f'{gt_root}/lib'], svc.mut.osal.gtest_link_dirs())

    # -------------------
    def _check_ruby(self):
        pth.proto.step('ubu: check ruby functions')

        if svc.pyosal.os_name == 'ubuntu':
            # only run on actual platform
            home = os.path.expanduser('~')
            rb_root = f'{home}/.vfox/cache/ruby/v-3.4.5/ruby-3.4.5'
            pth.ver.verify_equal(
                [
                    f'{rb_root}/include/ruby-3.4.0/x86_64-linux',
                    f'{rb_root}/include/ruby-3.4.0',
                ],
                svc.mut.osal.vfox_ruby_includes,
            )
            pth.ver.verify_equal([f'{rb_root}/lib'], svc.mut.osal.vfox_ruby_link_dirs)
            pth.ver.verify_equal('ruby-static', svc.mut.osal.vfox_ruby_libs)

    # -------------------
    def _check_python(self):
        pth.proto.step('ubu: check python functions')

        if svc.pyosal.os_name == 'ubuntu':
            # only run on actual platform
            home = os.path.expanduser('~')

            py_root = f'{home}/.vfox/cache/python/v-3.12.3/python-3.12.3'
            pth.ver.verify_equal([f'{py_root}/include/python3.12'], svc.mut.osal.vfox_python_includes)
            pth.ver.verify_equal([f'{py_root}/lib'], svc.mut.osal.vfox_python_link_dirs)
            pth.ver.verify_equal('python3.12', svc.mut.osal.vfox_python_libs)

    # -------------------
    def _check_nodejs(self):
        pth.proto.step('ubu: check nodejs functions')

        if svc.pyosal.os_name == 'ubuntu':
            # only run on actual platform
            home = os.path.expanduser('~')

            py_root = f'{home}/.vfox/cache/nodejs/v-24.16.0/nodejs-24.16.0'
            pth.ver.verify_equal([f'{py_root}/include/node'], svc.mut.osal.vfox_nodejs_includes)
            pth.ver.verify_equal([f'{py_root}'], svc.mut.osal.vfox_nodejs_link_dirs)
            pth.ver.verify_equal('node', svc.mut.osal.vfox_nodejs_libs)
