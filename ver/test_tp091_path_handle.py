import os
import unittest
from medver_pytest import pth

from src.pyalamake.path_handle import PathHandle
from tools.xplat_utils.os_specific import OsSpecific
from ver.helpers import svc
from ver.helpers.helper import Helper


# -------------------
class TestTp091PathHandle(unittest.TestCase):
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
    def test_tp091_path_handles(self):  # pylint: disable=too-many-statements
        pth.proto.protocol('tp091', 'check path handle behaviors')
        pth.proto.add_objective('check the management of paths in all OS')
        pth.proto.add_precondition('do_install has been run')

        # clean up from previous run
        svc.helper.del_build_dir()
        svc.helper.del_makefile()

        self._home = os.path.expanduser('~')
        self._check_ubu()
        self._check_macos()
        self._check_win()

    # --------------------
    def _check_ubu(self):
        pth.proto.step('check conversions work in ubuntu')
        # mock being on ubuntu
        svc.mut.gbl.os_name = 'ubuntu'

        name = svc.mut.gbl.mf_variables.set_get('PAM_ARD_LIB_DIR', '/home/userid//libraries')
        pth.ver.verify_equal('$(PAM_ARD_LIB_DIR)', name)
        ard_lib_dir = PathHandle(svc.mut.gbl.mf_variables.get_value('PAM_ARD_LIB_DIR'))
        pth.ver.verify_equal('/home/userid/libraries', ard_lib_dir.raw)
        pth.ver.verify_equal('/home/userid/libraries', ard_lib_dir.fixed)
        pth.ver.verify_equal('/home/userid/libraries', ard_lib_dir.embedded)

        ph = PathHandle('debug\\blink-dir')
        pth.ver.verify_equal('debug\\blink-dir', ph.raw)
        pth.ver.verify_equal('debug/blink-dir', ph.fixed)
        pth.ver.verify_equal('debug/blink-dir', ph.embedded)

        # must be same line in other check_xx
        ph1 = PathHandle(ph.fixed + '/' + ard_lib_dir.embedded + '/' + '/Servo/src')
        pth.ver.verify_equal('debug/blink-dir//home/userid/libraries//Servo/src', ph1.raw)
        pth.ver.verify_equal('debug/blink-dir/home/userid/libraries/Servo/src', ph1.fixed)
        pth.ver.verify_equal('debug/blink-dir/home/userid/libraries/Servo/src', ph1.embedded)

        if OsSpecific.os_name == 'ubuntu':
            ph = PathHandle('~\\debug\\other-dir')
            pth.ver.verify_equal('~\\debug\\other-dir', ph.raw)
            pth.ver.verify_equal(f'{self._home}/debug/other-dir', ph.fixed)
            pth.ver.verify_equal(f'{self._home}/debug/other-dir', ph.embedded)

            # must be same line in other check_xx
            ph1 = PathHandle(ph.fixed + '/' + ard_lib_dir.embedded + '/Servo/src')
            pth.ver.verify_equal(f'{self._home}/debug/other-dir//home/userid/libraries/Servo/src', ph1.raw)
            pth.ver.verify_equal(f'{self._home}/debug/other-dir/home/userid/libraries/Servo/src', ph1.fixed)
            pth.ver.verify_equal(f'{self._home}/debug/other-dir/home/userid/libraries/Servo/src', ph1.embedded)

            # must be same line in other check_xx
            ph2 = PathHandle(ph1.fixed + '\\' + 'servo.cpp')
            pth.ver.verify_equal(f'{self._home}/debug/other-dir/home/userid/libraries/Servo/src\\servo.cpp', ph2.raw)
            pth.ver.verify_equal(f'{self._home}/debug/other-dir/home/userid/libraries/Servo/src/servo.cpp', ph2.fixed)
            pth.ver.verify_equal(f'{self._home}/debug/other-dir/home/userid/libraries/Servo/src/servo.cpp',
                                 ph2.embedded)

    # --------------------
    def _check_macos(self):
        pth.proto.step('check conversions work in macos')
        # mock being on ubuntu
        svc.mut.gbl.os_name = 'macos'

        name = svc.mut.gbl.mf_variables.set_get('PAM_ARD_LIB_DIR', '/home/userid//libraries')
        pth.ver.verify_equal('$(PAM_ARD_LIB_DIR)', name)
        ard_lib_dir = PathHandle(svc.mut.gbl.mf_variables.get_value('PAM_ARD_LIB_DIR'))
        pth.ver.verify_equal('/home/userid/libraries', ard_lib_dir.raw)
        pth.ver.verify_equal('/home/userid/libraries', ard_lib_dir.fixed)
        pth.ver.verify_equal('/home/userid/libraries', ard_lib_dir.embedded)

        ph = PathHandle('debug\\blink-dir')
        pth.ver.verify_equal('debug\\blink-dir', ph.raw)
        pth.ver.verify_equal('debug/blink-dir', ph.fixed)
        pth.ver.verify_equal('debug/blink-dir', ph.embedded)

        # must be same line in other check_xx
        ph1 = PathHandle(ph.fixed + '/' + ard_lib_dir.embedded + '/' + '/Servo/src')
        pth.ver.verify_equal('debug/blink-dir//home/userid/libraries//Servo/src', ph1.raw)
        pth.ver.verify_equal('debug/blink-dir/home/userid/libraries/Servo/src', ph1.fixed)
        pth.ver.verify_equal('debug/blink-dir/home/userid/libraries/Servo/src', ph1.embedded)

        if OsSpecific.os_name == 'ubuntu':
            ph = PathHandle('~\\debug\\other-dir')
            pth.ver.verify_equal('~\\debug\\other-dir', ph.raw)
            pth.ver.verify_equal(f'{self._home}/debug/other-dir', ph.fixed)
            pth.ver.verify_equal(f'{self._home}/debug/other-dir', ph.embedded)

            # must be same line in other check_xx
            ph1 = PathHandle(ph.fixed + '/' + ard_lib_dir.embedded + '/Servo/src')
            pth.ver.verify_equal(f'{self._home}/debug/other-dir//home/userid/libraries/Servo/src', ph1.raw)
            pth.ver.verify_equal(f'{self._home}/debug/other-dir/home/userid/libraries/Servo/src', ph1.fixed)
            pth.ver.verify_equal(f'{self._home}/debug/other-dir/home/userid/libraries/Servo/src', ph1.embedded)

            # must be same line in other check_xx
            ph2 = PathHandle(ph1.fixed + '\\' + 'servo.cpp')
            pth.ver.verify_equal(f'{self._home}/debug/other-dir/home/userid/libraries/Servo/src\\servo.cpp', ph2.raw)
            pth.ver.verify_equal(f'{self._home}/debug/other-dir/home/userid/libraries/Servo/src/servo.cpp', ph2.fixed)
            pth.ver.verify_equal(f'{self._home}/debug/other-dir/home/userid/libraries/Servo/src/servo.cpp',
                                 ph2.embedded)

    # --------------------
    def _check_win(self):
        pth.proto.step('check conversions work in win')
        # mock being on windows/msys2
        svc.mut.gbl.os_name = 'win'

        name = svc.mut.gbl.mf_variables.set_get('PAM_ARD_LIB_DIR', f'C:/Users/micro//libraries')
        pth.ver.verify_equal('$(PAM_ARD_LIB_DIR)', name)
        ard_lib_dir = PathHandle(svc.mut.gbl.mf_variables.get_value('PAM_ARD_LIB_DIR'))
        pth.ver.verify_equal('C:/Users/micro/libraries', ard_lib_dir.raw)
        pth.ver.verify_equal('C:/Users/micro/libraries', ard_lib_dir.fixed)
        pth.ver.verify_equal('C:/Users/micro/libraries', ard_lib_dir.embedded)

        ph = PathHandle('debug\\blink-dir')
        pth.ver.verify_equal('debug\\blink-dir', ph.raw)
        pth.ver.verify_equal('debug/blink-dir', ph.fixed)
        pth.ver.verify_equal('debug/blink-dir', ph.embedded)

        # must be same line in other check_xx
        ph1 = PathHandle(ph.fixed + '/' + ard_lib_dir.embedded + '/' + '/Servo/src')
        pth.ver.verify_equal('debug/blink-dir/C:/Users/micro/libraries//Servo/src', ph1.raw)
        pth.ver.verify_equal('debug/blink-dir/c/Users/micro/libraries/Servo/src', ph1.fixed)
        pth.ver.verify_equal('debug/blink-dir/c/Users/micro/libraries/Servo/src', ph1.embedded)

        if OsSpecific.os_name == 'win':
            ph = PathHandle('~\\debug1\\other-dir')
            pth.ver.verify_equal('~\\debug1\\other-dir', ph.raw)
            pth.ver.verify_equal('C:/Users/micro/debug1/other-dir', ph.fixed)
            pth.ver.verify_equal('C:/Users/micro/debug1/other-dir', ph.embedded)

            # must be same line in other check_xx
            ph1 = PathHandle(ph.fixed + '/' + ard_lib_dir.embedded + '/Servo/src')
            pth.ver.verify_equal('C:/Users/micro/debug1/other-dir/C:/Users/micro/libraries/Servo/src', ph1.raw)
            pth.ver.verify_equal('C:/Users/micro/debug1/other-dir/c/Users/micro/libraries/Servo/src', ph1.fixed)
            pth.ver.verify_equal('C:/Users/micro/debug1/other-dir/c/Users/micro/libraries/Servo/src', ph1.embedded)

            # must be same line in other check_xx
            ph2 = PathHandle(ph1.fixed + '\\' + 'servo.cpp')
            pth.ver.verify_equal('C:/Users/micro/debug1/other-dir/c/Users/micro/libraries/Servo/src\\servo.cpp',
                                 ph2.raw)
            pth.ver.verify_equal('C:/Users/micro/debug1/other-dir/c/Users/micro/libraries/Servo/src/servo.cpp',
                                 ph2.fixed)
            pth.ver.verify_equal('C:/Users/micro/debug1/other-dir/c/Users/micro/libraries/Servo/src/servo.cpp',
                                 ph2.embedded)

        if OsSpecific.os_name == 'win':
            ph = PathHandle('y:\\debug2\\other-dir')
            pth.ver.verify_equal('y:\\debug2\\other-dir', ph.raw)
            pth.ver.verify_equal('y:/debug2/other-dir', ph.fixed)
            pth.ver.verify_equal('y:/debug2/other-dir', ph.embedded)

            # must be same line in other check_xx
            ph1 = PathHandle(ph.fixed + '/' + ard_lib_dir.embedded + '/Servo/src')
            pth.ver.verify_equal('y:/debug2/other-dir/C:/Users/micro/libraries/Servo/src', ph1.raw)
            pth.ver.verify_equal('y:/debug2/other-dir/c/Users/micro/libraries/Servo/src', ph1.fixed)
            pth.ver.verify_equal('y:/debug2/other-dir/c/Users/micro/libraries/Servo/src', ph1.embedded)

            # must be same line in other check_xx
            ph2 = PathHandle(ph1.fixed + '\\' + 'servo.cpp')
            pth.ver.verify_equal('y:/debug2/other-dir/c/Users/micro/libraries/Servo/src\\servo.cpp', ph2.raw)
            pth.ver.verify_equal('y:/debug2/other-dir/c/Users/micro/libraries/Servo/src/servo.cpp', ph2.fixed)
            pth.ver.verify_equal('y:/debug2/other-dir/c/Users/micro/libraries/Servo/src/servo.cpp', ph2.embedded)
