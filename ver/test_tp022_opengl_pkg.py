import unittest

from medver_pytest import pth

from tools.xplat_utils.os_specific import OsSpecific
from ver.helpers import svc
from ver.helpers.helper import Helper


# -------------------
class TestTp022OpenglPkg(unittest.TestCase):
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
    def test_tp022_opengl_pkg(self):
        pth.proto.protocol('tp022', 'gen for opengl package')
        pth.proto.add_objective('check the functions for OpenGL package')
        pth.proto.add_precondition('do_install has been run')

        # clean up from previous run
        svc.helper.del_build_dir()
        svc.helper.del_makefile()

        pth.proto.step('check opengl info')

        pkg = svc.mut.find_package('opengl')
        pth.ver.verify_not_none(pkg)
        if OsSpecific.os_name == 'ubu':
            pth.ver.verify_equal('/usr/include', pkg.include_dir)
            pth.ver.verify_equal(['glut', 'GLU', 'GL'], pkg.link_libs)

        if OsSpecific.os_name == 'macos':
            pth.ver.verify_equal([], pkg.include_dir)
            pth.ver.verify_equal([], pkg.link_libs)
            pth.ver.verify_equal(
                [
                    '-framework GLUT',
                    '-framework OpenGL',
                ],
                pkg.link_options,
            )
