import os
import unittest

from medver_pytest import pth

from tools.xplat_utils.os_specific import OsSpecific
from ver.helpers import svc
from ver.helpers.helper import Helper


# -------------------
class TestTp092MakefileVrbls(unittest.TestCase):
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
    def test_tp092_mf_variables(self):  # pylint: disable=too-many-statements
        pth.proto.protocol('tp092', 'check makefile variables')
        pth.proto.add_objective('check the creation and management of makefile variables')
        pth.proto.add_precondition('do_install has been run')

        # clean up from previous run
        svc.helper.del_build_dir()
        svc.helper.del_makefile()

        pth.proto.step('check it is created it in gbl')
        pth.ver.verify_not_none(svc.mut.gbl.mf_variables)

        pth.proto.step('check set and get functions')
        value = 'ut_01_val1'
        name = svc.mut.gbl.mf_variables.set_get('UT_01', value)
        pth.ver.verify_equal('$(UT_01)', name)
        pth.ver.verify_equal(value, svc.mut.gbl.mf_variables.get_value('UT_01'))
        value2 = 'ut_02_val2'

        pth.proto.step('unfix a path')
        home = os.path.expanduser('~')
        home = home.replace('\\', '/')
        path = svc.mut.gbl.mf_variables.unfix_path('$(HOME)/test1')
        pth.ver.verify_equal(f'{home}/test1', path)
        path = svc.mut.gbl.mf_variables.unfix_path('/prefix/$(HOME)/test2')
        if OsSpecific.os_name == 'win':
            pfx = '/'
        else:
            # ubuntu and macos already have a leading '/' in home
            pfx = ''
        pth.ver.verify_equal(f'/prefix{pfx}{home}/test2', path)
        path = svc.mut.gbl.mf_variables.unfix_path('$(HOME)/prefix/$(HOME)/test3')
        pth.ver.verify_equal(f'{home}/prefix{pfx}{home}/test3', path)

        pth.proto.step('check set changes the value')
        svc.mut.ut_svc.log.ut_clear()
        svc.mut.gbl.mf_variables.set('UT_01', value2)
        pth.ver.verify_equal(value2, svc.mut.gbl.mf_variables.get_value('UT_01'))
        pth.ver.verify_equal(3, len(svc.mut.ut_svc.log.ut_lines))
        pth.ver.verify_equal('WARN set: Makefile variable: UT_01 changed:', svc.mut.ut_svc.log.ut_lines[0])
        pth.ver.verify_equal('WARN    was: "ut_01_val1"', svc.mut.ut_svc.log.ut_lines[1])
        pth.ver.verify_equal('WARN     to: "ut_02_val2"', svc.mut.ut_svc.log.ut_lines[2])

        pth.proto.step('check bad names')
        svc.mut.ut_svc.log.ut_clear()
        name2 = svc.mut.gbl.mf_variables.get_use('UT_BAD1')
        pth.ver.verify_equal('$(UT_BAD1)', name2)
        pth.ver.verify_equal(1, len(svc.mut.ut_svc.log.ut_lines))
        pth.ver.verify_equal('WARN get_use: Makefile variable: UT_BAD1 not in current list',
                             svc.mut.ut_svc.log.ut_lines[0])

        svc.mut.ut_svc.log.ut_clear()
        value3 = svc.mut.gbl.mf_variables.get_value('UT_BAD2')
        pth.ver.verify_equal('', value3)
        pth.ver.verify_equal(1, len(svc.mut.ut_svc.log.ut_lines))
        pth.ver.verify_equal('WARN get_value: Makefile variable: UT_BAD2 not in current list',
                             svc.mut.ut_svc.log.ut_lines[0])

        exp_values = [
            ['HOME', home],
            ['UT_01', 'ut_02_val2'],
        ]
        posn = 0
        for key, value in svc.mut.gbl.mf_variables.generator():
            pth.ver.verify_equal(exp_values[posn][0], key)
            pth.ver.verify_equal(exp_values[posn][1], value)
            posn += 1
        pth.ver.verify_equal(len(exp_values), posn)
