import unittest

from medver_pytest import pth

from ver.helpers import svc
from ver.helpers.helper import Helper


# -------------------
class TestTp021Swig(unittest.TestCase):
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
    def test_tp021_swig(self):
        pth.proto.protocol('tp021', 'gen for swig')
        pth.proto.add_objective('check the generation of a swig target')
        pth.proto.add_precondition('do_install has been run')

        # clean up from previous run
        svc.helper.del_build_dir()
        svc.helper.del_makefile()

        pth.proto.step('create swig target')
        tgt = svc.mut.create('swig_name', 'swig')
        tgt.engine('python')
        tgt.set_cpp()  # gens .cpp
        tgt.add_sources([
            'src5/example.i',
        ])
        pth.ver.verify_equal('swig_name', tgt.target)
        pth.ver.verify_equal('swig', tgt.target_type, reqids=['srs-050'])  # swig exists
        # TODO add opts()

        # --- values set during gen_target()
        svc.mut.makefile(svc.helper.makefile_path)

        pth.ver.verify_equal(['swig_name-init', 'swig_name-gen'], tgt.rules)
        # targets to clean
        pth.ver.verify_equal({'swig_name-dir/src5/example.i.cpp/*.cpp': 1}, tgt.clean)

        # --- make help
        pth.proto.step('check make help output for swig')
        rc, out = svc.helper.run_make('help')
        pth.ver.verify_equal(0, rc)

        svc.log.ut_clear()
        for line in out.split('\n'):
            svc.log.info(line)
        pth.ver.verify_equal(8, len(svc.log.ut_lines))
        pth.ver.verify_equal('Available targets:', svc.log.ut_lines[0])
        pth.ver.verify_equal('  \x1b[32;01mall                              '
                             '  \x1b[0m build all', svc.log.ut_lines[1])
        pth.ver.verify_equal('  \x1b[32;01mclean                            '
                             '  \x1b[0m clean files', svc.log.ut_lines[2])
        pth.ver.verify_equal('  \x1b[32;01mhelp                             '
                             '  \x1b[0m this help info', svc.log.ut_lines[3])
        pth.ver.verify_equal('  \x1b[32;01mswig_name                      '
                             '    \x1b[0m build swig_name', svc.log.ut_lines[4])
        pth.ver.verify_equal('    \x1b[32;01mswig_name-clean                '
                             '    \x1b[0m swig_name: clean files in this target', svc.log.ut_lines[5])
        pth.ver.verify_equal('    \x1b[32;01mswig_name-gen                  '
                             '    \x1b[0m swig_name: genned source files', svc.log.ut_lines[6])
        pth.ver.verify_equal('    \x1b[32;01mswig_name-init                 '
                             '    \x1b[0m swig_name: initialize for debug build', svc.log.ut_lines[7])

        # TODO gen C
        # TODO gen ruby, jsc, v8, node, napi
