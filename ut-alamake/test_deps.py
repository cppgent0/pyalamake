import sys
import time
from falcon_logger import FalconLogger

from tools.xplat_utils.os_specific import OsSpecific


# -------------------
class App:
    # -------------------
    def __init__(self):
        self._log = FalconLogger(mode='immediate')
        self._log.set_format('prefix')

        self._verbose = False

        self._count_tgt_types = 0
        self._count_variants = 0
        self._rc = 0
        self._overallrc = 0
        self._lines = []

    # -------------------
    def run(self):
        start_time = time.time()
        self._log.line('checking dependencies')
        self.run_arduino_apps()
        self.run_arduino_cores()
        self.run_c_cpp_apps()
        self.run_shared_libs()
        self.run_static_libs()
        self.run_gtests()
        self.run_swig_gens()
        self.run_swig_testers()
        self.run_lib_testers()
        elapsed = time.time() - start_time

        self._log.raw('')
        rc, lines = OsSpecific.run_cmd(f'make current_os')
        for line in lines:
            self._log.line(line)
        self._overallrc += rc
        self._log.line(f'done: rc={self._overallrc}')
        self._log.raw('')
        self._log.line('stats:')
        self._log.line(f'   {"tgt types": <10}: {self._count_tgt_types: >3}')
        self._log.line(f'   {"variants": <10}: {self._count_variants: >3}')
        self._log.line(f'   {"elapsed": <10}: {round(elapsed, 1): >5.1f} seconds')

        sys.exit(self._overallrc)

    # === test arduino apps

    # -------------------
    def run_arduino_app(self, tgt, clean_type):
        self.do_run(f'{tgt}', clean_type)
        self.do_run(f'{tgt}-init', clean_type)
        self.do_run(f'{tgt}-build', clean_type)
        self.do_run(f'{tgt}-link', clean_type)
        self.do_run(f'{tgt}-upload', clean_type)
        self.do_run(f'{tgt}-clean', clean_type)

    # -------------------
    # run: none, init, build, link, upload, clean
    def run_arduino_apps(self):
        self._count_tgt_types += 1
        self._log.highlight('running arduino apps')
        targets = ['blink', 'blink2']
        for tgt in targets:
            self.run_arduino_app(tgt, 'use_clean')
            self.run_arduino_app(tgt, 'use_rm')

    # === test arduino core

    # -------------------
    def run_arduino_core(self, tgt, clean_type):
        self.do_run(f'{tgt}', clean_type)
        self.do_run(f'{tgt}-init', clean_type)
        self.do_run(f'{tgt}-build', clean_type)
        self.do_run(f'{tgt}-link', clean_type)
        self.do_run(f'{tgt}-clean', clean_type)

    # -------------------
    # run: none, build, clean, init, link
    def run_arduino_cores(self):
        self._count_tgt_types += 1
        self._log.highlight('running arduino cores')
        targets = ["core"]
        for tgt in targets:
            self.run_arduino_core(tgt, 'use_clean')
            self.run_arduino_core(tgt, 'use_rm')

    # # === test c/c++ apps
    def run_c_cpp_app(self, tgt, clean_type):
        self.do_run(f'{tgt}', clean_type)
        self.do_run(f'{tgt}-init', clean_type)
        self.do_run(f'{tgt}-build', clean_type)
        self.do_run(f'{tgt}-link', clean_type)
        self.do_run(f'{tgt}-run', clean_type)
        self.do_run(f'{tgt}-clean', clean_type)

    # -------------------
    # run: none, build, clean, init, link, run
    def run_c_cpp_apps(self):
        self._count_tgt_types += 1
        self._log.highlight('running c/c++ apps')
        targets = ('hello', 'hello_c', 'cpiptest')
        for tgt in targets:
            self.run_c_cpp_app(tgt, 'use_clean')
            self.run_c_cpp_app(tgt, 'use_rm')

    # === test shared (.so/dll) libraries

    # -------------------
    def run_shared_lib(self, tgt, clean_type):
        self.do_run(f'{tgt}', clean_type)
        self.do_run(f'{tgt}-init', clean_type)
        self.do_run(f'{tgt}-build', clean_type)
        self.do_run(f'{tgt}-shared', clean_type)
        self.do_run(f'{tgt}-clean', clean_type)

    # -------------------
    # run: none, init, build, shared, clean
    def run_shared_libs(self):
        self._count_tgt_types += 1
        self._log.highlight('running shared libs')
        targets = ('c_shared', 'log_shared')
        for tgt in targets:
            self.run_shared_lib(tgt, 'use_clean')
            self.run_shared_lib(tgt, 'use_rm')

    # === test static (.a) libraries

    # -------------------
    def run_static_library(self, tgt, clean_type):
        self.do_run(f'{tgt}', clean_type)
        self.do_run(f'{tgt}-init', clean_type)
        self.do_run(f'{tgt}-build', clean_type)
        self.do_run(f'{tgt}-static', clean_type)
        self.do_run(f'{tgt}-clean', clean_type)

    # -------------------
    # run: none, init, build, static, clean
    def run_static_libs(self):
        self._count_tgt_types += 1
        self._log.highlight('running static libs')
        targets = ('c_static', 'log_static')
        for tgt in targets:
            self.run_static_library(tgt, 'use_clean')
            self.run_static_library(tgt, 'use_rm')

    # === test gtest

    # -------------------
    def run_gtest(self, tgt, clean_type):
        self.do_run(f'{tgt}', clean_type)
        self.do_run(f'{tgt}-cov-reset', clean_type)
        self.do_run(f'{tgt}-init', clean_type)
        self.do_run(f'{tgt}-build', clean_type)
        self.do_run(f'{tgt}-cov', clean_type)
        self.do_run(f'{tgt}-link', clean_type)
        self.do_run(f'{tgt}-run', clean_type)
        self.do_run(f'{tgt}-clean', clean_type)

    # -------------------
    # run: none, build, clean, cov, cov-reset, init, link, run
    def run_gtests(self):
        self._count_tgt_types += 1
        self._log.highlight('running gtests')
        targets = ('ut', 'ut_cpip')
        for tgt in targets:
            self.run_gtest(tgt, 'use_clean')
            self.run_gtest(tgt, 'use_rm')

    # === test swig gen (from .i)

    # -------------------
    def run_swig_gen(self, tgt, clean_type):
        self.do_run(f'{tgt}', clean_type)
        self.do_run(f'{tgt}-init', clean_type)
        self.do_run(f'{tgt}-gen', clean_type)
        self.do_run(f'{tgt}-clean', clean_type)

    # -------------------
    # run: none, clean, gen, init
    def run_swig_gens(self):
        self._count_tgt_types += 1
        self._log.highlight('running swig gens')
        targets = ('py_example', 'rb_example', 'js_example')
        for tgt in targets:
            self.run_swig_gen(tgt, 'use_clean')
            self.run_swig_gen(tgt, 'use_rm')

    # === test swig gen and create .so/.dll

    # --------------------
    def run_swig_tester(self, tgt1, tgt2, clean_type):
        self.do_run_2steps(tgt1, tgt2, clean_type, '')
        self.do_run_2steps(tgt1, f'{tgt2}-init', clean_type, '')
        self.do_run_2steps(tgt1, f'{tgt2}-build', clean_type, '')
        self.do_run_2steps(tgt1, f'{tgt2}-shared', clean_type, '')
        self.do_run_2steps(tgt1, f'{tgt2}-clean', clean_type, '')

    # -------------------
    # run: none init build, clean, init, shared
    def run_swig_testers(self):
        self._count_tgt_types += 1
        self._log.highlight('running swig testers'
                            '')
        self.run_swig_tester('py_example', 'swig_py_test', 'use_clean')
        self.run_swig_tester('py_example', 'swig_py_test', 'use_rm')
        self.run_swig_tester('rb_example', 'swig_rb_test', 'use_clean')
        self.run_swig_tester('rb_example', 'swig_rb_test', 'use_rm')

    # === test shared/static libraries

    # --------------------
    def run_lib_tester(self, tgt1, tgt2, clean_type, lib_path=''):
        self.do_run_2steps(tgt1, tgt2, clean_type, lib_path)
        self.do_run_2steps(tgt1, f'{tgt2}-init', clean_type, lib_path)
        self.do_run_2steps(tgt1, f'{tgt2}-build', clean_type, lib_path)
        self.do_run_2steps(tgt1, f'{tgt2}-link', clean_type, lib_path)
        self.do_run_2steps(tgt1, f'{tgt2}-run', clean_type, lib_path)
        self.do_run_2steps(tgt1, f'{tgt2}-clean', clean_type, lib_path)

    # --------------------
    # run: none, build, clean, init, link, run
    def run_lib_testers(self):
        self._count_tgt_types += 1
        self._log.highlight('running lib testers')
        # --- shared libs
        self.run_lib_tester('log_shared', 'log_test_shared', 'use_clean', 'debug')
        self.run_lib_tester('log_shared', 'log_test_shared', 'use_rm', 'debug')
        self.run_lib_tester('c_shared', 'log_c_shared', 'use_clean', 'debug')
        self.run_lib_tester('c_shared', 'log_c_shared', 'use_rm', 'debug')
        # --- static libs
        self.run_lib_tester('log_static', 'log_test_static', 'use_clean', '')
        self.run_lib_tester('log_static', 'log_test_static', 'use_rm', '')
        self.run_lib_tester('c_static', 'log_c_static', 'use_clean', '')
        self.run_lib_tester('c_static', 'log_c_static', 'use_rm', '')

    # === utilities

    # --------------------
    def do_run(self, tgt, clean_type):
        self.run_init()
        self._lines.append(f'---- make {tgt: <20} with: {clean_type}')
        self.do_clean(clean_type)
        self._run_cmd(f'make "{tgt}"')

        self._check_log()

    # --------------------
    def do_run_2steps(self, tgt1, tgt2, clean_type, lib_path):
        self.run_init()
        self._lines.append(f'---- make {tgt1}/{tgt2} with: {clean_type}')
        self.do_clean(clean_type)
        self._run_cmd(f'make "{tgt1}"')

        if lib_path == '':
            cmd = f'make "{tgt2}"'
        else:
            cmd = f'LD_LIBRARY_PATH="./{lib_path}" make "{tgt2}"'
        self._run_cmd(cmd)

        self._check_log()

    # --------------------
    def run_init(self):
        self._count_variants += 1
        self._lines = []
        self._rc = 0

    # --------------------
    def do_clean(self, clean_type):
        if clean_type == 'use_clean':
            cmd = 'make clean'
        else:
            cmd = 'rm -rf debug'
        self._run_cmd(cmd)

    # --------------------
    def _run_cmd(self, cmd):
        self._lines.append(f'  -> {cmd}')
        rc, lines = OsSpecific.run_cmd(cmd)
        self.log_rc(rc, lines)

    # --------------------
    def log_rc(self, rc, lines):
        for line in lines:
            self._lines.append(f'       {line}')
        self._lines.append(f'     rc={rc} -----')
        self._rc += rc

    # --------------------
    def _check_log(self):
        if self._verbose or self._rc != 0:
            for line in self._lines:
                self._log.raw(line)
            self._log.raw('')
        else:
            self._log.dot()
        self._overallrc += self._rc


# -------------------
def main():
    app = App()
    app.run()


# -------------------
main()
