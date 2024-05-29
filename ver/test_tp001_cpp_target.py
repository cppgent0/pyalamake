import unittest

from medver_pytest import pth

from ver.helpers import svc
from ver.helpers.helper import Helper


# -------------------
class TestTp001Todo(unittest.TestCase):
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
    def test_tp001_cpp_target(self):
        pth.proto.protocol('tp-001', 'gen for cpp targets')
        pth.proto.add_objective('check initial state ')
        pth.proto.add_precondition('do_install has been run')

        pth.proto.step('check current version')
        pth.ver.verify_equal('0.0.1', svc.mut.version)

        # TODO del debug folder
        # TODO del Makefile

        pth.proto.step('create cpp target')
        tgt = svc.mut.create('cpp_name', 'cpp')
        pth.ver.verify_equal('cpp_name', tgt.target)
        pth.ver.verify_equal('cpp', tgt.target_type, reqids=['srs-050'])  # cpp exists
        pth.ver.verify_equal([], tgt.sources)  # initially empty
        pth.ver.verify_equal([], tgt.include_directories)  # initially empty

        # --- sources
        tgt.add_sources('src1')  # add a string
        pth.ver.verify_equal(['src1'], tgt.sources, reqids=['srs-002'])  # has added source
        tgt.add_sources(['src2', 'src3'])  # add a list
        pth.ver.verify_equal(['src1', 'src2', 'src3'], tgt.sources, reqids=['srs-002'])  # has added source
        # TODO set_sources()

        # --- include dirs
        tgt.add_include_directories('inc1')  # add a string
        pth.ver.verify_equal(['inc1'], tgt.include_directories, reqids=['srs-003'])  # has added include dirs
        tgt.add_include_directories(['inc2', 'inc3'])  # add a list
        pth.ver.verify_equal(['inc1', 'inc2', 'inc3'], tgt.include_directories, reqids=['srs-003'])  # has added include dirs
        # TODO set_include_directories()

        # --- values set during gen_target()
        svc.mut.makefile()

        pth.ver.verify_equal('debug', tgt.build_dir, reqids=['srs-001'])  # default is debug

        pth.ver.verify_equal(['cpp_name-init', 'cpp_name-build', 'cpp_name-link'], tgt.rules)
        # targets to clean
        pth.ver.verify_equal({'cpp_name-dir/*.o': 1,  # obj files
                              'cpp_name-dir/*.d': 1,  # dependecy files
                              'cpp_name': 1},  # main executable
                             tgt.clean)

        # TODO base - lines?

        # --- make help
        pth.proto.step('check make help output')
        rc, out = svc.helper.run_make('help')
        pth.ver.verify_equal(0, rc)

        for line in out.split('\n'):
            svc.log.info(line)
        pth.ver.verify_equal(8, len(svc.log.lines))
        pth.ver.verify_equal('Available targets:', svc.log.lines[0])
        # pth.ver.verify_equal('  abc                                 build abc', svc.log.lines[1])
