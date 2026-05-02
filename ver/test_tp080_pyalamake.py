import re
import unittest

import pytest
from medver_pytest import pth

from tools.xplat_utils.os_specific import OsSpecific
from ver.helpers import svc
from ver.helpers.helper import Helper


# -------------------
class TestTp080Pyalamake(unittest.TestCase):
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
    def test_tp080_pyalamake(self):  # pylint: disable=too-many-statements
        pth.proto.protocol('tp080', 'remaining pyalamake functions')
        pth.proto.add_objective('check the remaining functions in pyalamake main')
        pth.proto.add_precondition('do_install has been run')

        # clean up from previous run
        svc.helper.del_build_dir()
        svc.helper.del_makefile()

        pth.proto.step('check os')
        if svc.mut.gbl.os_name == 'ubuntu':
            pth.ver.verify_true(svc.mut.is_ubuntu)
            pth.ver.verify_false(svc.mut.is_rpi)
            pth.ver.verify_false(svc.mut.is_win)
            pth.ver.verify_false(svc.mut.is_macos)

        pth.proto.step('check gbl()')
        pth.ver.verify_equal('debug', svc.mut.gbl.build_dir)
        svc.mut.gbl.set_build_dir('release')
        pth.ver.verify_equal('release', svc.mut.gbl.build_dir, reqids=['srs-180'])

        pth.proto.step('check invalid target type')
        with pytest.raises(SystemExit) as excp:
            svc.mut.create('bad', 'unknown')
        pth.ver.verify_equal(SystemExit, excp.type, reqids=['srs-181'])  # sys.exit abort
        out, _ = self.captured.readouterr()
        pth.ver.verify_equal('ABRT valid target types: cpp cpp-lib c c-lib gtest arduino swig manual', out.strip())

        pth.proto.step('check abort works')
        self.captured.readouterr()
        with pytest.raises(SystemExit) as excp:
            svc.mut.abort('test of abort')
        pth.ver.verify_equal(SystemExit, excp.type, reqids=['srs-181'])  # sys.exit abort
        out, _ = self.captured.readouterr()
        pth.ver.verify_equal('ABRT test of abort', out.strip())

        pth.proto.step('check bad package')
        self.captured.readouterr()
        with pytest.raises(SystemExit) as excp:
            svc.mut.find_package('bad_pkg')
        pth.ver.verify_equal(SystemExit, excp.type, reqids=['srs-181'])  # sys.exit abort
        out, _ = self.captured.readouterr()
        pth.ver.verify_equal('ABRT unknown package: bad_pkg', out.strip())

        pth.proto.step('check misc fns')
        logger = svc.mut.log
        logger.dbg('test of logger')
        osal = svc.mut.osal
        pth.ver.verify_true(osal.isdir('~'))
        version = svc.mut.version
        pth.ver.verify_true(re.match(r'\d+\.\d+\.\d+', version))

        port = svc.mut.get_port('0000:1111')
        pth.ver.verify_is_none(port)

        port = svc.mut.get_port('1A86:7523')
        if OsSpecific.os_name == 'macos':
            exp_port = r'/dev/cu.usbserial-\d+'
        elif OsSpecific.os_name == 'win':
            exp_port = r'COM\d'
        else:  # ubuntu
            exp_port = r'/dev/ttyUSB\d'
        pth.ver.verify_regex(port, exp_port)
        # pth.ver.verify_equal(exp_port, port)

        print('')  # fixes output when PASSED

    # --------------------
    @pytest.fixture(autouse=True)
    def capfd(self, capfd):
        self.captured = capfd  # pylint: disable=attribute-defined-outside-init
