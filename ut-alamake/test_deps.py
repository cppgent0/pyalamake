import sys
import time

from falcon_logger import FalconLogger

from tools.xplat_utils.os_specific import OsSpecific


# -------------------
## tests all targets in the makefile
class App:
    # -------------------
    ## constructor
    def __init__(self):
        ## the logger
        self._log = FalconLogger(mode='immediate')
        self._log.set_format('prefix')

        ## whether to write all log lines to the screen or only if non-zero rc
        self._verbose = False

        ## how many target types were run
        self._count_tgt_types = 0
        ## how many total test variants were run
        self._count_variants = 0
        ## the current rc for the current test variant
        self._rc = 0
        ## the current log lines for the current test variant
        self._lines = []
        ## The overall rc
        self._overallrc = 0

    # -------------------
    ## run the tests
    # @return None
    def run(self):
        start_time = time.time()
        self._log.line('checking dependencies')
        self._run_arduino_apps()
        self._run_arduino_cores()
        self._run_c_cpp_apps()
        self._run_shared_libs()
        self._run_static_libs()
        self._run_gtests()
        self._run_swig_gens()
        self._run_swig_testers()
        self._run_lib_testers()
        elapsed = time.time() - start_time

        self._log.raw('')
        rc, lines = OsSpecific.run_cmd('make current_os')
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
    ## run tests for given arduino app target
    # @param tgt         the target to run
    # @param clean_type  either use_rm or use_clean
    # @return None
    def _run_arduino_app(self, tgt, clean_type):
        self._do_run(f'{tgt}', clean_type)
        self._do_run(f'{tgt}-init', clean_type)
        self._do_run(f'{tgt}-build', clean_type)
        self._do_run(f'{tgt}-link', clean_type)
        self._do_run(f'{tgt}-upload', clean_type)
        self._do_run(f'{tgt}-clean', clean_type)

    # -------------------
    ## run tests for all arduino app targets.
    # @return None
    def _run_arduino_apps(self):
        self._count_tgt_types += 1
        self._log.highlight('running arduino apps')
        targets = ['blink', 'blink2']
        for tgt in targets:
            self._run_arduino_app(tgt, 'use_clean')
            self._run_arduino_app(tgt, 'use_rm')

    # === test arduino core

    # -------------------
    ## run tests for given arduino core target
    # @param tgt         the target to run
    # @param clean_type  either use_rm or use_clean
    # @return None
    def _run_arduino_core(self, tgt, clean_type):
        self._do_run(f'{tgt}', clean_type)
        self._do_run(f'{tgt}-init', clean_type)
        self._do_run(f'{tgt}-build', clean_type)
        self._do_run(f'{tgt}-link', clean_type)
        self._do_run(f'{tgt}-clean', clean_type)

    # -------------------
    ## run tests for all arduino core targets.
    # @return None
    def _run_arduino_cores(self):
        self._count_tgt_types += 1
        self._log.highlight('running arduino cores')
        targets = ['core']
        for tgt in targets:
            self._run_arduino_core(tgt, 'use_clean')
            self._run_arduino_core(tgt, 'use_rm')

    # === test c/c++ apps

    # -------------------
    ## run tests for given c/c++ app target
    # @param tgt         the target to run
    # @param clean_type  either use_rm or use_clean
    # @return None
    def _run_c_cpp_app(self, tgt, clean_type):
        self._do_run(f'{tgt}', clean_type)
        self._do_run(f'{tgt}-init', clean_type)
        self._do_run(f'{tgt}-build', clean_type)
        self._do_run(f'{tgt}-link', clean_type)
        self._do_run(f'{tgt}-run', clean_type)
        self._do_run(f'{tgt}-clean', clean_type)

    # -------------------
    ## run tests for all C/C++ core targets.
    # @return None
    def _run_c_cpp_apps(self):
        self._count_tgt_types += 1
        self._log.highlight('running c/c++ apps')
        targets = ('hello', 'hello_c', 'cpiptest')
        for tgt in targets:
            self._run_c_cpp_app(tgt, 'use_clean')
            self._run_c_cpp_app(tgt, 'use_rm')

    # === test shared (.so/dll) libraries

    # -------------------
    ## run tests for given shared lib target
    # @param tgt         the target to run
    # @param clean_type  either use_rm or use_clean
    # @return None
    def _run_shared_lib(self, tgt, clean_type):
        self._do_run(f'{tgt}', clean_type)
        self._do_run(f'{tgt}-init', clean_type)
        self._do_run(f'{tgt}-build', clean_type)
        self._do_run(f'{tgt}-shared', clean_type)
        self._do_run(f'{tgt}-clean', clean_type)

    # -------------------
    ## run tests for all shared lib targets.
    # @return None
    def _run_shared_libs(self):
        self._count_tgt_types += 1
        self._log.highlight('running shared libs')
        targets = ('c_shared', 'log_shared')
        for tgt in targets:
            self._run_shared_lib(tgt, 'use_clean')
            self._run_shared_lib(tgt, 'use_rm')

    # === test static (.a) libraries

    # -------------------
    ## run tests for given static lib target
    # @param tgt         the target to run
    # @param clean_type  either use_rm or use_clean
    # @return None
    def _run_static_library(self, tgt, clean_type):
        self._do_run(f'{tgt}', clean_type)
        self._do_run(f'{tgt}-init', clean_type)
        self._do_run(f'{tgt}-build', clean_type)
        self._do_run(f'{tgt}-static', clean_type)
        self._do_run(f'{tgt}-clean', clean_type)

    # -------------------
    ## run tests for all static lib targets.
    # @return None
    def _run_static_libs(self):
        self._count_tgt_types += 1
        self._log.highlight('running static libs')
        targets = ('c_static', 'log_static')
        for tgt in targets:
            self._run_static_library(tgt, 'use_clean')
            self._run_static_library(tgt, 'use_rm')

    # === test gtest

    # -------------------
    ## run tests for given gtest target
    # @param tgt         the target to run
    # @param clean_type  either use_rm or use_clean
    # @return None
    def _run_gtest(self, tgt, clean_type):
        self._do_run(f'{tgt}', clean_type)
        self._do_run(f'{tgt}-cov-reset', clean_type)
        self._do_run(f'{tgt}-init', clean_type)
        self._do_run(f'{tgt}-build', clean_type)
        self._do_run(f'{tgt}-cov', clean_type)
        self._do_run(f'{tgt}-link', clean_type)
        self._do_run(f'{tgt}-run', clean_type)
        self._do_run(f'{tgt}-clean', clean_type)

    # -------------------
    ## run tests for all Gtest targets.
    # @return None
    def _run_gtests(self):
        self._count_tgt_types += 1
        self._log.highlight('running gtests')
        targets = ('ut', 'ut_cpip')
        for tgt in targets:
            self._run_gtest(tgt, 'use_clean')
            self._run_gtest(tgt, 'use_rm')

    # === test swig gen (from .i)

    # -------------------
    ## run tests for given SWIG generate target
    # @param tgt         the target to run
    # @param clean_type  either use_rm or use_clean
    # @return None
    def _run_swig_gen(self, tgt, clean_type):
        self._do_run(f'{tgt}', clean_type)
        self._do_run(f'{tgt}-init', clean_type)
        self._do_run(f'{tgt}-gen', clean_type)
        self._do_run(f'{tgt}-clean', clean_type)

    # -------------------
    ## run tests for all SWIG generation targets.
    # @return None
    def _run_swig_gens(self):
        self._count_tgt_types += 1
        self._log.highlight('running swig gens')
        targets = ('py_example', 'rb_example', 'js_example')
        for tgt in targets:
            self._run_swig_gen(tgt, 'use_clean')
            self._run_swig_gen(tgt, 'use_rm')

    # === test swig gen and create .so/.dll

    # --------------------
    ## run tests for given SWIG target
    # @param tgt1        the target to run to generate source files from SWIG
    # @param tgt2        the target to run the generated files
    # @param clean_type  either use_rm or use_clean
    # @return None
    def _run_swig_tester(self, tgt1, tgt2, clean_type):
        self._do_run_2steps(tgt1, tgt2, clean_type, '')
        self._do_run_2steps(tgt1, f'{tgt2}-init', clean_type, '')
        self._do_run_2steps(tgt1, f'{tgt2}-build', clean_type, '')
        self._do_run_2steps(tgt1, f'{tgt2}-shared', clean_type, '')
        self._do_run_2steps(tgt1, f'{tgt2}-clean', clean_type, '')

    # -------------------
    ## run tests for all SWIG tester targets.
    # @return None
    def _run_swig_testers(self):
        self._count_tgt_types += 1
        self._log.highlight('running swig testers'
                            '')
        self._run_swig_tester('py_example', 'swig_py_test', 'use_clean')
        self._run_swig_tester('py_example', 'swig_py_test', 'use_rm')
        self._run_swig_tester('rb_example', 'swig_rb_test', 'use_clean')
        self._run_swig_tester('rb_example', 'swig_rb_test', 'use_rm')

    # === test shared/static libraries

    # --------------------
    ## run tests for given library target
    # @param tgt1        the target to run to generate the shared/static lib
    # @param tgt2        the target to run the tests on the shared/static lib
    # @param clean_type  either use_rm or use_clean
    # @param lib_path    the path to use (if any) for locating the library
    # @return None
    def _run_lib_tester(self, tgt1, tgt2, clean_type, lib_path=''):
        self._do_run_2steps(tgt1, tgt2, clean_type, lib_path)
        self._do_run_2steps(tgt1, f'{tgt2}-init', clean_type, lib_path)
        self._do_run_2steps(tgt1, f'{tgt2}-build', clean_type, lib_path)
        self._do_run_2steps(tgt1, f'{tgt2}-link', clean_type, lib_path)
        self._do_run_2steps(tgt1, f'{tgt2}-run', clean_type, lib_path)
        self._do_run_2steps(tgt1, f'{tgt2}-clean', clean_type, lib_path)

    # --------------------
    ## run tests for all lib tester targets.
    # @return None
    def _run_lib_testers(self):
        self._count_tgt_types += 1
        self._log.highlight('running lib testers')
        # --- shared libs
        self._run_lib_tester('log_shared', 'log_test_shared', 'use_clean', 'debug')
        self._run_lib_tester('log_shared', 'log_test_shared', 'use_rm', 'debug')
        self._run_lib_tester('c_shared', 'log_c_shared', 'use_clean', 'debug')
        self._run_lib_tester('c_shared', 'log_c_shared', 'use_rm', 'debug')
        # --- static libs
        self._run_lib_tester('log_static', 'log_test_static', 'use_clean', '')
        self._run_lib_tester('log_static', 'log_test_static', 'use_rm', '')
        self._run_lib_tester('c_static', 'log_c_static', 'use_clean', '')
        self._run_lib_tester('c_static', 'log_c_static', 'use_rm', '')

    # === utilities

    # --------------------
    ## run a test:
    #  * do the requested clean
    #  * run the command
    #  * check the rc and capture the log
    #
    # @param tgt          the target to run
    # @param clean_type   the type of clean to run
    def _do_run(self, tgt, clean_type):
        self._run_init()
        self._lines.append(f'---- make {tgt: <20} with: {clean_type}')
        self._do_clean(clean_type)
        self._run_cmd(f'make "{tgt}"')

        self._check_log()

    # --------------------
    ## run a test with 2 steps:
    #  * do the requested clean
    #  * run the first command
    #  * check the rc and capture the log
    #  * run the second command
    #  * check the rc and capture the log
    #
    # @param tgt1         the 1st target to run
    # @param tgt2         the 2nd target to run
    # @param clean_type   the type of clean to run
    # @param lib_path     the path to where the shared library exists
    def _do_run_2steps(self, tgt1, tgt2, clean_type, lib_path):
        self._run_init()
        self._lines.append(f'---- make {tgt1}/{tgt2} with: {clean_type}')
        self._do_clean(clean_type)
        self._run_cmd(f'make "{tgt1}"')

        if lib_path == '':
            cmd = f'make "{tgt2}"'
        else:
            cmd = f'LD_LIBRARY_PATH="./{lib_path}" make "{tgt2}"'
        self._run_cmd(cmd)

        self._check_log()

    # --------------------
    ## initial setup for a test run
    # @return None
    def _run_init(self):
        self._count_variants += 1
        self._lines = []
        self._rc = 0

    # --------------------
    ## do the requested clean
    # @param clean_type   the clean to perform
    # @return None
    def _do_clean(self, clean_type):
        if clean_type == 'use_clean':
            cmd = 'make clean'
        else:
            cmd = 'rm -rf debug'
        self._run_cmd(cmd)

    # --------------------
    ## run a command and capture the log lines and rc
    # @param cmd   the command to run
    # @return None
    def _run_cmd(self, cmd):
        self._lines.append(f'  -> {cmd}')
        rc, lines = OsSpecific.run_cmd(cmd)
        self._log_rc(rc, lines)

    # --------------------
    ## capture the return code and log lines from a command run
    # @param rc     the return code
    # @param lines  the log lines
    # @return None
    def _log_rc(self, rc, lines):
        for line in lines:
            self._lines.append(f'       {line}')
        self._lines.append(f'     rc={rc} -----')
        self._rc += rc

    # --------------------
    ## check if the rc was non-zero or if in verbose mode.
    # If so, write the log lines to the screen
    # otherwise write a dot to show progress
    # @return None
    def _check_log(self):
        if self._verbose or self._rc != 0:
            for line in self._lines:
                self._log.raw(line)
            self._log.raw('')
        else:
            self._log.dot()
        self._overallrc += self._rc


# -------------------
## mainline
# @return None
def main():
    app = App()
    app.run()


# -------------------
## mainline invocation
main()
