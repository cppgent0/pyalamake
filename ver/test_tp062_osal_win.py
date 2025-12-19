import os
import unittest

from medver_pytest import pth

from tools.xplat_utils.os_specific import OsSpecific
from ver.helpers import svc
from ver.helpers.helper import Helper


# -------------------
class TestTp062OsalWin(unittest.TestCase):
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
    def test_tp062_osal_win(self):
        pth.proto.protocol('tp062', 'check osal conversions')
        pth.proto.add_objective('check the OSAL functions for cross-platform behavior')
        pth.proto.add_precondition('do_install has been run')

        # clean up from previous run
        svc.helper.del_build_dir()
        svc.helper.del_makefile()

        # mock being on windows/msys2
        svc.mut.gbl.os_name = 'win'

        self._check_isfile()
        self._check_isdir()
        self._check_fix_path()

    # -------------------
    def _check_isfile(self):
        pth.proto.step('win: check os.path.isfile no variables')

        if OsSpecific.os_name == 'win':
            # should work ok on windows/msys2
            # --- fully expanded
            path = os.path.expanduser('y:/cpip/cpip/logger/logger.cpp')
            pth.ver.verify_equal(True, os.path.isfile(path))
            pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

            # --- msys2 compatible
            path = '/y/cpip/cpip/logger/logger.cpp'
            pth.ver.verify_equal(False, os.path.isfile(path))
            pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

        path = './README.md'
        pth.ver.verify_equal(True, os.path.isfile(path))
        pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

        if OsSpecific.os_name == 'win':
            # no drive, with backslashes or forward slashes
            path = 'tools\\install\\do_install_ubu'
            pth.ver.verify_equal(True, os.path.isfile(path))
            pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

        path = 'tools/install/do_install_ubu'
        pth.ver.verify_equal(True, os.path.isfile(path))
        pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

    # -------------------
    def _check_isdir(self):
        pth.proto.step('win: check os.path.isdir no variables')

        # with tilde
        path = '~/projects'
        pth.ver.verify_equal(True, os.path.isdir(os.path.expanduser(path)))
        pth.ver.verify_equal(True, svc.mut.osal.isdir(path))

        path = 'out/dir1/dir2'
        os.makedirs(path, exist_ok=True)

        path = 'out/dir1/dir2'
        pth.ver.verify_equal(True, os.path.isdir(path))
        pth.ver.verify_equal(True, svc.mut.osal.isdir(path))

        if OsSpecific.os_name == 'win':
            # these should work ok in windows
            exp_os_result = True
        else:
            exp_os_result = False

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

        if OsSpecific.os_name == 'win':
            path = '/c/Users'
            pth.ver.verify_equal(False, os.path.isdir(path))
            pth.ver.verify_equal(True, svc.mut.osal.isdir(path))

    # -------------------
    def _check_fix_path(self):
        pth.proto.step('win: check fix_path()')

        if OsSpecific.os_name == 'win':
            # mix of single and double backslashes
            pth.ver.verify_equal('C:/User/bob/file1', svc.mut.osal.fix_path('C:\\User\\bob\\file1'))
            pth.ver.verify_equal('D:/User/bob/file2', svc.mut.osal.fix_path('D:\\User\\bob\\file2'))
            pth.ver.verify_equal('Y:/User/bob/file3', svc.mut.osal.fix_path('Y:\\User\\bob/file3'))
            pth.ver.verify_equal('/c/User/bob/file4', svc.mut.osal.fix_path('/c/User/bob/file4'))

        path = 'out/dir1/dir2'

        pth.ver.verify_equal(path, svc.mut.osal.fix_path('out\\dir1\\dir2'))
        pth.ver.verify_equal(path, svc.mut.osal.fix_path('out/dir1\\dir2'))
        pth.ver.verify_equal(path, svc.mut.osal.fix_path('out\\dir1\\\\dir2'))
        pth.ver.verify_equal(path, svc.mut.osal.fix_path('out\\dir1/dir2'))
        pth.ver.verify_equal(path, svc.mut.osal.fix_path('out/dir1//dir2'))

        home = os.path.expanduser('~')
        if OsSpecific.os_name != 'win':
            # windows doesn't use $(HOME)
            pth.ver.verify_equal('/home/arrizza/bin/file0', svc.mut.osal.fix_path(f'{home}\\bin//file0'))

        pth.proto.step('win: fix_path() with prefix in the path')
        if OsSpecific.os_name == 'win':
            pth.ver.verify_equal('pre/fix/c/User/bob/file1', svc.mut.osal.fix_path('pre/fix/C:\\User\\bob\\file1'))
            pth.ver.verify_equal('pre/fix/d/User/bob/file2', svc.mut.osal.fix_path('pre/fix/D:\\User\\bob\\file2'))
            pth.ver.verify_equal('pre/fix/y/User/bob/file3', svc.mut.osal.fix_path('pre/fix/Y:\\User\\bob/file3'))
            pth.ver.verify_equal('pre/fix/c/User/bob/file4', svc.mut.osal.fix_path('pre/fix//c/User/bob/file4'))
