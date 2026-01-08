import unittest

from medver_pytest import pth

from src.pyalamake.svc import svc as pamsvc
from tools.xplat_utils.os_specific import OsSpecific
from ver.helpers import svc
from ver.helpers.helper import Helper


# -------------------
class TestTp012CppLibShared(unittest.TestCase):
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
    def test_tp012_cpp_lib_shared(self):  # pylint: disable=too-many-statements
        pth.proto.protocol('tp012', 'gen for cpp shared lib')
        pth.proto.add_objective('check the generation of a C++ shared lib target')
        pth.proto.add_precondition('do_install has been run')

        # clean up from previous run
        svc.helper.del_build_dir()
        svc.helper.del_makefile()

        pth.proto.step('create cpp shared lib')
        tgt = svc.mut.create('cpp_lib_name', 'cpp-lib')
        tgt.set_type('shared')
        pth.ver.verify_equal('shared', tgt.lib_type)
        pth.ver.verify_equal('cpp_lib_name', tgt.target)
        pth.ver.verify_equal('cpp-lib', tgt.target_type, reqids=['srs-050'])  # cpp-lib exists
        pth.ver.verify_equal([], tgt.sources)  # initially empty
        pth.ver.verify_equal([], tgt.include_directories)  # initially empty
        pth.ver.verify_equal([], tgt.link_libraries)  # initially empty
        if OsSpecific.os_name == 'macos':
            pth.ver.verify_equal('g++-15', tgt.compiler)
        else:
            pth.ver.verify_equal('$(PAM_GPP)', tgt.compiler)
        tgt.compiler = 'cpp'
        pth.ver.verify_equal('cpp', tgt.compiler)

        # related globals
        pth.ver.verify_equal('debug', pamsvc.gbl.build_dir, reqids=['srs-001'])  # default is debug

        # --- sources
        tgt.add_sources('src1')  # add a string
        pth.ver.verify_equal(['src1'], tgt.sources, reqids=['srs-002'])  # has added source
        tgt.add_sources(['src2', 'src3'])  # add a list
        pth.ver.verify_equal(['src1', 'src2', 'src3'], tgt.sources, reqids=['srs-002'])  # has added source

        # --- include dirs
        tgt.add_include_directories('inc1')  # add a string
        pth.ver.verify_equal(['inc1'], tgt.include_directories, reqids=['srs-003'])  # has added include dirs
        tgt.add_include_directories(['inc2', 'inc3'])  # add a list
        pth.ver.verify_equal(['inc1', 'inc2', 'inc3'], tgt.include_directories,
                             reqids=['srs-003'])  # has added include dirs

        # --- link libraries and files
        tgt.add_link_libraries('pthread')  # add a string
        pth.ver.verify_equal(['pthread'], tgt.link_libraries, reqids=['srs-005'])  # has added library
        tgt.add_link_libraries(['gcovr', 'other'])  # add a list
        pth.ver.verify_equal(['pthread', 'gcovr', 'other'], tgt.link_libraries,
                             reqids=['srs-005'])  # has added link libraries
        tgt.add_link_files('mylib')  # add a string
        pth.ver.verify_equal(['mylib'], tgt.link_files, reqids=['srs-006'])  # has added link libraries

        # --- values set during gen_target()
        svc.mut.makefile(svc.helper.makefile_path)

        pth.ver.verify_equal(['cpp_lib_name-init', 'cpp_lib_name-build', 'cpp_lib_name-shared'], tgt.rules)
        # targets to clean
        if OsSpecific.os_name == 'win':
            shared_ext = 'dll'
        else:
            shared_ext = 'so'
        pth.ver.verify_equal({'cpp_lib_name-dir/*.o': 1,  # obj files
                              'cpp_lib_name-dir/*.d': 1,  # dependency files
                              f'libcpp_lib_name.{shared_ext}': 1},  # shared lib
                             tgt.clean)

        # --- make help
        pth.proto.step('check make help output')
        rc, out = svc.helper.run_make('help')
        pth.ver.verify_equal(0, rc)

        for line in out.split('\n'):
            svc.log.info(line)
        pth.ver.verify_equal(9, len(svc.log.ut_lines))
        pth.ver.verify_equal('Available targets:', svc.log.ut_lines[0])
        pth.ver.verify_equal('  \x1b[32;01mall                              '
                             '  \x1b[0m build all', svc.log.ut_lines[1])
        pth.ver.verify_equal('  \x1b[32;01mclean                            '
                             '  \x1b[0m clean files', svc.log.ut_lines[2])
        pth.ver.verify_equal('  \x1b[32;01mcpp_lib_name                     '
                             '  \x1b[0m build cpp_lib_name', svc.log.ut_lines[3])
        pth.ver.verify_equal('    \x1b[32;01mcpp_lib_name-build             '
                             '    \x1b[0m cpp_lib_name: build source files', svc.log.ut_lines[4])
        pth.ver.verify_equal('    \x1b[32;01mcpp_lib_name-clean             '
                             '    \x1b[0m cpp_lib_name: clean files in this target', svc.log.ut_lines[5])
        pth.ver.verify_equal('    \x1b[32;01mcpp_lib_name-init              '
                             '    \x1b[0m cpp_lib_name: initialize for debug build', svc.log.ut_lines[6])
        pth.ver.verify_equal('    \x1b[32;01mcpp_lib_name-shared            '
                             '    \x1b[0m cpp_lib_name: link', svc.log.ut_lines[7])
        pth.ver.verify_equal('  \x1b[32;01mhelp                             '
                             '  \x1b[0m this help info', svc.log.ut_lines[8])
