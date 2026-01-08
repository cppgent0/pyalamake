import unittest

from medver_pytest import pth

from tools.xplat_utils.os_specific import OsSpecific
from ver.helpers import svc
from ver.helpers.helper import Helper


# pylint: disable=protected-access, too-many-statements

# -------------------
class TestTp071TargetBaseMisc(unittest.TestCase):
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
    def test_tp071_target_base_misc(self):
        pth.proto.protocol('tp071', 'misc behavior in target base')
        pth.proto.add_objective('check TargetBase functions for setting common args')
        pth.proto.add_precondition('do_install has been run')

        # clean up from previous run
        svc.helper.del_build_dir()
        svc.helper.del_makefile()

        # set svc.gbl.quiet and so gen_clean()
        svc.mut.cfg_quiet_clean(True)

        pth.proto.step('check for warnings for missing include directories')
        tgt = svc.mut.create('cpp3', 'cpp')
        tgt.add_homebrew()
        tgt.add_compile_options('-comp_opt=1')
        tgt.add_link_options('-link_opt=2')
        tgt.add_include_directories('inc_dir3')
        if OsSpecific.os_name == 'macos':
            tgt.add_include_directories('/opt/homebrew/include')
        elif OsSpecific.os_name == 'win':
            tgt.add_include_directories('c:/msys64/mingw64/include')
        else:  # ubuntu
            tgt.add_include_directories('/usr/include')
        tgt.add_link_directories('link_dir4')
        tgt.check()
        tgt2 = svc.mut.create('cpp4', 'cpp')
        tgt2.check()
        svc.mut.makefile(svc.helper.makefile_path)

        # for posn, line in enumerate(svc.mut.ut_svc.log.ut_lines):
        #     print(f'line{posn:<3}: {line}')
        pth.ver.verify_equal('WARN cpp3: include directory inc_dir3 not found',
                             svc.mut.ut_svc.log.ut_lines[2])
        pth.ver.verify_equal('WARN cpp3: include directory inc_dir3 not found',
                             svc.mut.ut_svc.log.ut_lines[7])
