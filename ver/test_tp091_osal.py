import os
import unittest

from medver_pytest import pth

from ver.helpers import svc
from ver.helpers.helper import Helper


# -------------------
class TestTp091Osal(unittest.TestCase):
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
    def test_tp091_osal_ubu(self):  # pylint: disable=too-many-statements
        pth.proto.protocol('tp-091', 'check osal conversions')
        pth.proto.add_objective('check the OSAL functions for cross-platform behavior')
        pth.proto.add_precondition('do_install has been run')

        # clean up from previous run
        svc.helper.del_build_dir()
        svc.helper.del_makefile()

        # check fix_path is compatible with os.path
        pth.proto.step('check os.path.isfile/isdir')
        if svc.mut.gbl.os_name == 'win':
            # NOTE: os.path.isfile/isdir do not work with "/c/xx" formats, use osal.isdir/isfile instead

            # === isfile
            path = 'y:/cpip/cpip/logger/logger.cpp'
            pth.ver.verify_equal(True, os.path.isfile(path))
            pth.ver.verify_equal(True, svc.mut.osal.isfile(path))
            path = '/y/cpip/cpip/logger/logger.cpp'
            pth.ver.verify_equal(False, os.path.isfile(path))
            pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

            # no drive, with backslashes or forward slashes
            path = 'tools\\install\\do_install_msys2'
            pth.ver.verify_equal(True, os.path.isfile(path))
            pth.ver.verify_equal(True, svc.mut.osal.isfile(path))
            path = 'tools/install/do_install_msys2'
            pth.ver.verify_equal(True, os.path.isfile(path))
            pth.ver.verify_equal(True, svc.mut.osal.isfile(path))

            # === isdir
            path = 'y:/cpip/cpip/logger'
            pth.ver.verify_equal(True, os.path.isdir(path))
            pth.ver.verify_equal(True, svc.mut.osal.isdir(path))
            path = '/y/cpip/cpip/logger'
            pth.ver.verify_equal(False, os.path.isdir(path))
            pth.ver.verify_equal(True, svc.mut.osal.isdir(path))

            path = 'c:/msys64/mingw64/include'
            pth.ver.verify_equal(True, os.path.isdir(path))
            pth.ver.verify_equal(True, svc.mut.osal.isdir(path))
            path = '/c/msys64/mingw64/include'
            pth.ver.verify_equal(False, os.path.isdir(path))
            pth.ver.verify_equal(True, svc.mut.osal.isdir(path))

            # no drive, with backslashes or forward slashes
            path = 'tools\\install'
            pth.ver.verify_equal(True, os.path.isdir(path))
            pth.ver.verify_equal(True, svc.mut.osal.isdir(path))
            path = 'tools/install'
            pth.ver.verify_equal(True, os.path.isdir(path))
            pth.ver.verify_equal(True, svc.mut.osal.isdir(path))

        if svc.mut.gbl.os_name == 'ubuntu':
            pth.ver.verify_equal('$(HOME)/bin/file0', svc.mut.osal.fix_path('/home/arrizza\\bin//file0'))
        elif svc.mut.gbl.os_name == 'macos':
            pth.ver.verify_equal('$(HOME)/bin/file0', svc.mut.osal.fix_path('/Users/arrizza\\bin//file0'))
        elif svc.mut.gbl.os_name == 'win':
            # $HOME not used
            pth.ver.verify_equal('c:/Users/micro/bin/file0', svc.mut.osal.fix_path('c:\\Users/micro\\bin//file0'))

        pth.proto.step('check OSAL fix_path() for ubuntu')
        svc.mut.gbl.os_name = 'ubuntu'
        pth.ver.verify_equal('/usr/bin/file1', svc.mut.osal.fix_path('/usr/bin/file1'))
        pth.ver.verify_equal('/usr/bin/file2', svc.mut.osal.fix_path('/usr\\bin//file2'))

        pth.proto.step('check OSAL fix_path() for macos')
        svc.mut.gbl.os_name = 'macos'
        pth.ver.verify_equal('/usr/bin/file1', svc.mut.osal.fix_path('/usr/bin/file1'))
        pth.ver.verify_equal('/usr/bin/file2', svc.mut.osal.fix_path('/usr\\bin//file2'))

        pth.proto.step('check OSAL fix_path() for win')
        svc.mut.gbl.os_name = 'win'
        pth.ver.verify_equal('C:/User/bob/file1', svc.mut.osal.fix_path('C:\\User\\bob\\file1'))
        pth.ver.verify_equal('D:/User/bob/file2', svc.mut.osal.fix_path('D:\\User\\bob\\file2'))
        pth.ver.verify_equal('Y:/User/bob/file3', svc.mut.osal.fix_path('Y:\\User\\bob/file3'))
        pth.ver.verify_equal('/c/User/bob/file4', svc.mut.osal.fix_path('/c/User/bob/file4'))

        # with prefixes
        pth.ver.verify_equal('pre/fix/c/User/bob/file1', svc.mut.osal.fix_path('pre/fix/C:\\User\\bob\\file1'))
        pth.ver.verify_equal('pre/fix/d/User/bob/file2', svc.mut.osal.fix_path('pre/fix/D:\\User\\bob\\file2'))
        pth.ver.verify_equal('pre/fix/y/User/bob/file3', svc.mut.osal.fix_path('pre/fix/Y:\\User\\bob/file3'))
        pth.ver.verify_equal('pre/fix/c/User/bob/file4', svc.mut.osal.fix_path('pre/fix//c/User/bob/file4'))
