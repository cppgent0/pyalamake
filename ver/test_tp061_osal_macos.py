import os
import unittest

from medver_pytest import pth

from tools.xplat_utils.os_specific import OsSpecific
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
        self._check_fix_path()

    # -------------------
    def _check_isfile(self):
        pth.proto.step('macos: check os.path.isfile no variables')

        if OsSpecific.os_name != 'win':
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

        if OsSpecific.os_name != 'win':
            # no drive, with backslashes or forward slashes
            path = 'tools\\install\\do_install_ubu'
            pth.ver.verify_equal(False, os.path.isfile(path))
            pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

        path = 'tools/install/do_install_ubu'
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

    # -------------------
    def _check_fix_path(self):
        pth.proto.step('macos: check fix_path()')

        # if OsSpecific.os_name == 'win':
        #     # with full path: mix of single and double backslashes
        #     pth.ver.verify_equal('C:/User/bob/file1', svc.mut.osal.fix_path('C:\\User\\bob\\file1'))
        #     pth.ver.verify_equal('D:/User/bob/file2', svc.mut.osal.fix_path('D:\\User\\bob\\file2'))
        #     pth.ver.verify_equal('Y:/User/bob/file3', svc.mut.osal.fix_path('Y:\\User\\bob/file3'))
        #     pth.ver.verify_equal('/c/User/bob/file4', svc.mut.osal.fix_path('/c/User/bob/file4'))

        path = 'out/dir1/dir2'

        pth.ver.verify_equal(path, svc.mut.osal.fix_path('out\\dir1\\dir2'))
        pth.ver.verify_equal(path, svc.mut.osal.fix_path('out/dir1\\dir2'))
        pth.ver.verify_equal(path, svc.mut.osal.fix_path('out\\dir1\\\\dir2'))
        pth.ver.verify_equal(path, svc.mut.osal.fix_path('out\\dir1/dir2'))
        pth.ver.verify_equal(path, svc.mut.osal.fix_path('out/dir1//dir2'))

        # pth.ver.verify_equal('$(HOME)/bin/file0', svc.mut.osal.fix_path('/home/arrizza\\bin//file0'))
        # pth.ver.verify_equal('$(HOME)/bin/file0', svc.mut.osal.fix_path('/Users/arrizza\\bin//file0'))
        #
        # pth.ver.verify_equal('/usr/bin/file1', svc.mut.osal.fix_path('/usr/bin/file1'))
        # pth.ver.verify_equal('/usr/bin/file2', svc.mut.osal.fix_path('/usr\\bin//file2'))
