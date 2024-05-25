from .logger import Logger
from .svc import svc


# --------------------
class App:
    # --------------------
    def __init__(self):
        svc.log = Logger()
        self._targets = []

        self._fp = None
        self._tgt = None
        self._build_dir = None
        self._makefiles = []

    # --------------------
    def create(self, target_name, target_type):
        valid_types = [
            'arduino',
            'cpp',
            'gtest',
        ]

        for tgt in self._targets:
            if target_name == tgt.target:
                svc.abort(f'target name is already in use: {target_name}')
                return None

        if target_type == 'cpp':
            from .cpp_target import CppTarget
            impl = CppTarget(target_name)
            self._targets.append(impl)
        elif target_type == 'arduino':
            from .arduino_target import ArduinoTarget
            impl = ArduinoTarget(target_name)
            self._targets.append(impl)
        else:
            svc.log.err(f'unknown target type: {target_type}')
            svc.abort(f'valid target types: {" ".join(valid_types)} ')
            return None

        return impl

    # --------------------
    def makefile(self):
        # TODO allow release as well
        self._build_dir = 'debug'

        with open('Makefile', 'w', encoding='utf-8') as self._fp:
            rules = {}
            for tgt in self._targets:
                svc.log.dbg(f'target   : {tgt.target}')
                svc.log.dbg(f'type     : {tgt.target_type}')
                svc.log.dbg(f'source   : {tgt.source}')
                if tgt.target_type == 'arduino':
                    svc.log.dbg(f'port     : {tgt.avrdude_port}')
                    svc.log.dbg(f'baud_rate: {tgt.avrdude_baudrate}')

                self._gen_target(tgt)
                rules[tgt.target] = tgt.rules

            # gen rule for all
            rules_str = ''
            for tgt in rules:
                rules_str += f' {tgt} '
                rules_str += ' '.join(rules[tgt])
            self._writeln(f'.PHONY : all clean help {rules_str}')

            # has to be first target found otherwise clion can't parse it
            self._writeln('## build all')
            self._writeln(f'all: {rules_str}')

            # generate a single rule to build each target in total
            for tgt in rules:
                self._writeln(f'## build {tgt}')
                rules_str = ' '.join(rules[tgt])
                self._writeln(f'{tgt}: {rules_str}')

            self._writeln('')

            for mkfile in self._makefiles:
                self._writeln(f'-include {mkfile}')
            self._writeln('')

            self.gen_clean()
            self.gen_help()

    # --------------------
    def _gen_target(self, tgt):
        path = f'Makefile-{tgt.target}'
        with open(path, 'w', encoding='utf-8') as fp:
            self._makefiles.append(path)
            tgt.set_fp(fp)
            tgt.set_build_dir(self._build_dir)

            tgt.gen_target()

    # --------------------
    def gen_help(self):
        bslash = '\\'
        fslash = '/'
        openb = '{'
        closeb = '}'
        self._writeln('## this help screen')
        self._writeln(f'help:')
        self._writeln(f'\t@printf "Available targets:{bslash}n"')
        self._writeln(f'\t@awk \'{fslash}^[a-zA-Z{bslash}-{bslash}0-9%:{bslash}{bslash}]+/ {openb} {bslash}')
        self._writeln(f'          helpMessage = match(lastLine, {fslash}^## (.*){fslash}); {bslash}')
        self._writeln(f'          if (helpMessage) {openb} {bslash}')
        self._writeln(f'            helpCommand = $$1; {bslash}')
        self._writeln(f'            helpMessage = substr(lastLine, RSTART + 3, RLENGTH); {bslash}')
        self._writeln(f'            gsub("{bslash}{bslash}{bslash}{bslash}", "", helpCommand); {bslash}')
        self._writeln(f'            gsub(":+$$", "", helpCommand); {bslash}')
        self._writeln(f'            printf "  {bslash}x1b[32;01m%-35s{bslash}x1b[0m %s{bslash}n", helpCommand, helpMessage; {bslash}')
        self._writeln(f'          {closeb} {bslash}')
        self._writeln(f'       {closeb} {bslash}')
        self._writeln(f'       {openb} lastLine = $$0 {closeb}\' $(MAKEFILE_LIST) | sort -u')
        self._writeln(f'\t@printf "{bslash}n"')

    # --------------------
    def gen_clean(self):
        # TODO add quiet to add "@" on commands
        self._writeln('## clean files')
        self._writeln(f'clean:')
        self._writeln(f'\trm -f {self._build_dir}/*.o')
        self._writeln(f'\trm -f {self._build_dir}/*.d')
        self._writeln(f'\trm -f {self._build_dir}/*.a')
        self._writeln(f'\trm -f {self._build_dir}/*.hex')
        self._writeln(f'\trm -f {self._build_dir}/*.eep')
        self._writeln(f'\trm -f {self._build_dir}/*.elf')
        self._writeln('')

    # --------------------
    def _writeln(self, line):
        self._fp.write(line + '\n')


# TODO rename to a cool name
app = App()
