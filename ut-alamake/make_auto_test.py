from falcon_logger import FalconLogger

from tools.xplat_utils.os_specific import OsSpecific


# -------------------
## tests of all make targets
class AlaMakeAutoTest:
    # -------------------
    ## constructor
    def __init__(self):
        ## holds logger
        self._log = FalconLogger(max_entries=1, loop_delay=0.001)
        # self._log.set_format('prefix')

        ## holds number checks that are run
        self._checks_run = 0
        ## holds number checks that passed
        self._checks_pass = 0
        ## holds number checks that failed
        self._checks_fail = 0

        ## the targets to be done
        self._targets_todo = {}

    # -------------------
    ## initialize
    # @return None
    def init(self):
        # self.gen_clean()
        self.make_help()  # do this first to get all commands

    # -------------------
    ## terminate
    # report succes
    # @return None
    def term(self):
        self._report()

    # -------------------
    ## run the autotest
    # @return None
    def run(self):
        self.make_clean()
        self.do_all_tgts()
        # self.make_man1()

    # -------------------
    ## clean then generate the makefile
    #
    # @return None
    def gen_clean(self):
        from tools.xplat_utils.utils_fs import UtilsFs

        ufs = UtilsFs()
        ufs.safe_delete_tree('./debug')

        rc, lines = OsSpecific.run_cmd('./do_gen')
        self.check_equal(0, rc, None)
        for lineno, line in enumerate(lines):
            print(f'{lineno: >3}] {line}')

        # rc, lines = OsSpecific.run_cmd('make all')
        # for lineno, line in enumerate(lines):
        #     print(f'{lineno: >3}] {line}')
        # self.assertEqual(0, rc)

        #   1] make: *** No rule to make target
        #   '/c/Users/micro/Arduino/libraries/Servo/src/avr/Servo.cpp',
        #   needed by 'blink-build'.  Stop.

    # -------------------
    ## run make help
    #
    # @return None
    def make_help(self):
        rc, lines = OsSpecific.run_cmd('make help')
        self.check_equal(0, rc, None)

        self._targets_todo = {}
        for line in lines:
            if line.startswith('  [32;01m'):
                line = line.replace('  [32;01m', '')
                tgt = line.split(' ')[0]
                if tgt in ['all', 'help']:
                    continue
                self._targets_todo[tgt] = {
                    'done': False,
                    'result': True,  # optimistic
                    'rc': 0,
                }

    # -------------------
    ## run make clean
    #
    # @return None
    def make_clean(self):
        tgt = 'clean'
        self._run_target(tgt)

    # -------------------
    ## run all the targets one by one
    #
    # @return None
    def do_all_tgts(self):
        for tgt, info in self._targets_todo.items():
            if info['done']:
                self._log.dbg(f'already done: {tgt: <20}, skipping')
                continue

            self._run_target(tgt)

    # -------------------
    ## run the given target
    #
    # @param tgt   the target to run
    # @return None
    def _run_target(self, tgt):
        tgt_len = len(tgt)
        self._log.highlight(f'running target {tgt}   {"=" * (35 - tgt_len)}')
        self._targets_todo[tgt]['done'] = True
        rc, lines = OsSpecific.run_cmd(f'make {tgt}')
        self._targets_todo[tgt]['rc'] = rc
        self.check_equal(0, rc, tgt)
        self._log.line(f'{tgt: <20}: {len(lines)} lines')
        self._log.num_output(lines)
        self._log.raw('')

    # -------------------
    ## check if the actual value matches the expected value
    # for the current target
    #
    # @param exp   the expected value
    # @param act   the actual value
    # @param tgt   the current target
    # @return None
    def check_equal(self, exp, act, tgt):
        self._checks_run += 1
        if exp == act:
            self._checks_pass += 1
            return

        if tgt:
            self._targets_todo[tgt]['result'] = False
        self._checks_fail += 1
        print('failed: line-todo')
        print(f'  exp: {exp}')
        print(f'  act: {act}')

    # -------------------
    ## report the results from the autotest
    #
    # @return None
    def _report(self):
        self._log.raw('')
        self._log.highlight('Test results:')
        self._log.info(f'   checks run : {self._checks_run: >3}')
        self._log.info(f'   checks pass: {self._checks_pass: >3}')
        self._log.info(f'   checks fail: {self._checks_fail: >3}')

        self._log.raw('')
        self._log.highlight('Missing targets: >>')
        self._log.info(f'   {"target": <20}:  {"done": >6} {"passed": >6}  {"rc": >6}')
        self._log.info(f'   {"-" * 20}   {"-" * 6} {"-" * 6} {"-" * 6}')
        for tgt, info in self._targets_todo.items():
            self._log.info(f'   {tgt: <20}:  {str(info["done"]): >6} '
                           f'{str(info["result"]): >6} {info["rc"]: >6}')
        self._log.raw('   <<')


# -------------------
def main():
    tst = AlaMakeAutoTest()
    tst.init()
    tst.run()
    tst.term()


# -------------------
main()
