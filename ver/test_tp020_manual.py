import unittest

from medver_pytest import pth

from ver.helpers import svc
from ver.helpers.helper import Helper


# -------------------
class TestTp020Manual(unittest.TestCase):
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
    def test_tp020_manual(self):
        pth.proto.protocol('tp-020', 'gen for manual')
        pth.proto.add_objective('check the generation of a manual target')
        pth.proto.add_precondition('do_install has been run')

        # clean up from previous run
        svc.helper.del_build_dir()
        svc.helper.del_makefile()

        pth.proto.step('create manual target')
        tgt = svc.mut.create('manual_name', 'manual')
        pth.ver.verify_equal('manual_name', tgt.target)
        pth.ver.verify_equal('manual', tgt.target_type, reqids=['srs-050'])  # cpp-lib exists

        tgt.add_command('@echo "manual_name line1"')
        tgt.add_command('@echo "manual_name line2"')
        # tgt.add_dependency('other_step')
        tgt.set_help('run manual_name')

        # --- values set during gen_target()
        svc.mut.makefile(svc.helper.makefile_path)

        pth.ver.verify_equal([], tgt.rules)
        # targets to clean
        pth.ver.verify_equal({}, tgt.clean)

        # --- make help
        pth.proto.step('check make help output')
        rc, out = svc.helper.run_make('help')
        pth.ver.verify_equal(0, rc)

        svc.log.ut_clear()
        for line in out.split('\n'):
            svc.log.info(line)
        pth.ver.verify_equal(5, len(svc.log.ut_lines))
        pth.ver.verify_equal('Available targets:', svc.log.ut_lines[0])
        pth.ver.verify_equal('  \x1b[32;01mall                              '
                             '  \x1b[0m build all', svc.log.ut_lines[1])
        pth.ver.verify_equal('  \x1b[32;01mclean                            '
                             '  \x1b[0m clean files', svc.log.ut_lines[2])
        pth.ver.verify_equal('  \x1b[32;01mhelp                             '
                             '  \x1b[0m this help info', svc.log.ut_lines[3])
        pth.ver.verify_equal('  \x1b[32;01mmanual_name                      '
                             '  \x1b[0m run manual_name', svc.log.ut_lines[4])

        # --- make run
        pth.proto.step('check run')
        rc, out = svc.helper.run_make('manual_name')
        pth.ver.verify_equal(0, rc)
        svc.log.ut_clear()
        for line in out.split('\n'):
            svc.log.info(line)
        pth.ver.verify_equal(2, len(svc.log.ut_lines))
        pth.ver.verify_equal('manual_name line1', svc.log.ut_lines[0])
        pth.ver.verify_equal('manual_name line2', svc.log.ut_lines[1])

        # TODO add dependency