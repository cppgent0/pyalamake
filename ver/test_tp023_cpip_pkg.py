import os
import unittest

import pytest
from medver_pytest import pth

from tools.xplat_utils.os_specific import OsSpecific
from ver.helpers import svc
from ver.helpers.helper import Helper


# -------------------
class TestTp023CpipPkg(unittest.TestCase):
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
    def test_tp023_cpip_pkg(self):
        pth.proto.protocol('tp023', 'gen for cpip packages')
        pth.proto.add_objective('check the functions for CPIP package')
        pth.proto.add_precondition('do_install has been run')

        # clean up from previous run
        svc.helper.del_build_dir()
        svc.helper.del_makefile()

        pth.proto.step('check info for cpip.logger')
        pkg = svc.mut.find_package('cpip.logger')
        pth.ver.verify_not_none(pkg)
        if OsSpecific.os_name == 'win':
            path = 'y:/cpip'
        else:
            path = os.path.expanduser(os.path.join('~', 'projects', 'cpip'))
        src_path1 = os.path.join(path, 'cpip', 'logger', 'logger.h')
        src_path1 = src_path1.replace('\\', '/')
        src_path2 = os.path.join(path, 'cpip', 'logger', 'logger.cpp')
        src_path2 = src_path2.replace('\\', '/')
        pth.ver.verify_equal(path, pkg.include_dir)
        pth.ver.verify_equal([src_path1, src_path2], pkg.src)

        pth.proto.step('check bad pkg name')
        self.captured.readouterr()
        with pytest.raises(SystemExit) as excp:
            svc.mut.find_package('cpip.bad_value')
        pth.ver.verify_equal(SystemExit, excp.type)  # sys.exit abort
        out, _ = self.captured.readouterr()
        lines = out.strip().split('\n')
        pth.ver.verify_equal('ERR  do_cpip: unknown pkg: bad_value', lines[0])
        pth.ver.verify_equal('', lines[1])
        pth.ver.verify_equal('ABRT could not find info for cpip package: bad_value', lines[2])

        print('')  # fixes output when PASSED

    # --------------------
    @pytest.fixture(autouse=True)
    def capfd(self, capfd):
        self.captured = capfd  # pylint: disable=attribute-defined-outside-init
