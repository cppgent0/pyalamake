import unittest

from devpy_mod_template.lib.logger_null import LoggerNull as log
from devpy_mod_template.lib.todo_module_name import TodoModuleName


# -------------------
## UT for TODO ...
class TestTodo(unittest.TestCase):

    # --------------------
    ## done once at start of the unit test suite
    @classmethod
    def setUpClass(cls):
        pass

    # -------------------
    ## done once at start of each unit test in the suite
    def setUp(self):
        print('')
        self.mut = TodoModuleName()

    # -------------------
    ## done once at end of each unit test in the suite
    def tearDown(self):
        pass

    # --------------------
    ## done once at end of the unit test suite
    @classmethod
    def tearDownClass(cls):
        pass

    # -------------------
    # @pytest.mark.skip(reason='skip')
    def test_todo_1(self):
        log.ut_clear()
        log.ut_state = True
        log.info('line1')
        log.ut_state = False
        log.info('line2')
        self.assertEqual(1, len(log.ut_lines))
        self.assertEqual('line1', log.ut_lines[0])

        self.assertTrue(self.mut.do_ut_true())
        self.assertFalse(self.mut.do_ut_false())
