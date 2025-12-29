import unittest

import pytest
from medver_pytest import pth

from ver.helpers import svc
from ver.helpers.helper import Helper


# -------------------
class TestTp018LibBase(unittest.TestCase):
    # --------------------
    @classmethod
    def setUpClass(cls):
        cls.captured = None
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
    def test_tp018_lib_base(self):  # pylint: disable=too-many-statements
        pth.proto.protocol('tp018', 'gen for c/c++ lib base')
        pth.proto.add_objective('check misc. functions of C/C++ library base class')
        pth.proto.add_precondition('do_install has been run')

        # clean up from previous run
        svc.helper.del_build_dir()
        svc.helper.del_makefile()

        pth.proto.step('create c static lib')
        tgt = svc.mut.create('c_lib_name', 'c-lib')

        with pytest.raises(SystemExit) as excp:
            tgt.set_type('bad_value')
        pth.ver.verify_equal(SystemExit, excp.type, reqids=['srs-105'])  # sys.exit abort

        out, _ = self.captured.readouterr()
        pth.ver.verify_equal('ABRT invalid library type, expected [\'static\', \'shared\', \'bundle\'], '
                             'actual: bad_value',
                             out.strip())
        print('')  # fixes output when PASSED

    # --------------------
    @pytest.fixture(autouse=True)
    def capfd(self, capfd):
        self.captured = capfd
