from tools.xplat_utils.pyosal import pyosal


# --------------------
## holds global information
class Gbl:
    ## hold the name of the build directory; default is debug
    build_dir = 'debug'
    ## holds the current OS name
    os_name = 'unknown'

    ## only do this once in cpp/gtest
    genned_empty_rule = False

    ## set clean commands to be quiet (prefix with '@')
    quiet_clean = False
    ## generate the compile_commands.json file
    gen_compile_commands = True
    ## makefile variables
    mf_variables = None

    # --------------------
    ## constructor
    def __init__(self):
        ## holds the current OS name
        self.os_name = pyosal.os_name

    # --------------------
    ## override the default build directory name
    #
    # @param build_dir  the new build directory
    # @return None
    def set_build_dir(self, build_dir):
        ## see Gbl.build_dir
        self.build_dir = build_dir
