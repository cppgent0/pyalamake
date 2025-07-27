from falcon_logger import FalconLogger

from tools.xplat_utils.os_specific import OsSpecific


# -------------------
## tests of all make targets
class AlaMakeAutoTest:
    # -------------------
    def __init__(self):
        self._log = FalconLogger(max_entries=1, loop_delay=0.001)
        # self._log.set_format('prefix')

        self._checks_run = 0
        self._checks_pass = 0
        self._checks_fail = 0

        self._targets_todo = {}

    # -------------------
    def init(self):
        # self.gen_clean()
        self.make_help()  # do this first to get all commands

    # -------------------
    def term(self):
        self._report()

    # -------------------
    def run(self):
        self.make_clean()
        self.do_all_tgts()
        # self.make_man1()

    # -------------------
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
    def make_help(self):
        cmd = 'make help'
        rc, lines = OsSpecific.run_cmd(cmd)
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
                    'rc': 0,
                }

    # -------------------
    def make_clean(self):
        tgt = 'clean'
        self._run_target(tgt)
        # self._targets_todo[tgt]['done'] = True
        # rc, lines = OsSpecific.run_cmd(f'make {tgt}')
        # self.check_equal(0, rc, tgt)
        # self._log.line(f'{tgt: <20}: {len(lines)} lines')
        # self._log.num_output(lines)

    # -------------------
    def do_all_tgts(self):
        for tgt, info in self._targets_todo.items():
            if info['done']:
                self._log.dbg(f'already done: {tgt: <20}, skipping')
                continue

            self._run_target(tgt)
            # self._log.highlight(f'running target {tgt: <20} ============')
            # self._targets_todo[tgt]['done'] = True
            # rc, lines = OsSpecific.run_cmd(f'make {tgt}')
            # self.check_equal(0, rc, tgt)
            # self._log.line(f'{tgt: <20}: {len(lines)} lines')
            # self._log.num_output(lines)

    # -------------------
    def _run_target(self, tgt):
        tgt_len = len(tgt)
        self._log.highlight(f'running target {tgt}   {'=' * (35 - tgt_len)}')
        self._targets_todo[tgt]['done'] = True
        rc, lines = OsSpecific.run_cmd(f'make {tgt}')
        self.check_equal(0, rc, tgt)
        self._log.line(f'{tgt: <20}: {len(lines)} lines')
        self._log.num_output(lines)
        self._log.raw('')

    # -------------------
    def check_equal(self, exp, act, cmd):
        self._checks_run += 1
        if exp == act:
            if cmd:
                self._targets_todo[cmd]['result'] = True
            self._checks_pass += 1
            return

        if cmd:
            self._targets_todo[cmd]['result'] = False
        self._checks_fail += 1
        print(f'failed: line-todo')
        print(f'  exp: {exp}')
        print(f'  act: {act}')

    # -------------------
    def _report(self):
        self._log.raw('')
        self._log.highlight('Test results:')
        self._log.info(f'   checks run : {self._checks_run: >3}')
        self._log.info(f'   checks pass: {self._checks_pass: >3}')
        self._log.info(f'   checks fail: {self._checks_fail: >3}')

        self._log.raw('')
        self._log.highlight('Missing targets: >>')
        self._log.info(f'   {"target": <20}:  {"done": >6} {"passed": >6}')
        self._log.info(f'   {'-' * 20}   {'-' * 6} {'-' * 6}')
        for cmd, info in self._targets_todo.items():
            self._log.info(f'   {cmd: <20}:  {str(info["done"]): >6} {str(info["result"]): >6}')
        self._log.raw('   <<')

    # self._log.raw('')
    # self._log.highlight('Missing commands: >>')
    # set1 = set(self._cmds_done)
    # set2 = set(self._cmds_todo)
    # for cmd in list(set2 - set1):
    #     self._log.info(f'   make {cmd}')
    # self._log.highlight('   <<')


# -------------------
def main():
    tst = AlaMakeAutoTest()
    tst.init()
    tst.run()
    tst.term()


# -------------------
main()
