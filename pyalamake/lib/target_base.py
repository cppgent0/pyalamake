from .svc import svc


# --------------------
class TargetBase:
    # --------------------
    def __init__(self, target_name):
        self._target = target_name
        self._src_files = []
        self._build_dir = None
        self._rules = []
        self._clean = {}
        self._lines = []

    # --------------------
    @property
    def target(self):
        return self._target

    # --------------------
    @property
    def lines(self):
        return self._lines

    # --------------------
    def add_rule(self, rule):
        self._rules.append(rule)

    # --------------------
    @property
    def rules(self):
        return self._rules

    # --------------------
    def add_clean(self, pattern):
        if pattern not in self._clean:
            self._clean[pattern] = 1

    # --------------------
    @property
    def clean(self):
        return self._clean

    # --------------------
    def add_sources(self, srcs):
        if isinstance(srcs, list):
            for src in srcs:
                self._src_files.append(src)
        elif isinstance(srcs, str):
            self._src_files.append(srcs)
        else:
            svc.abort(f'add_sources: can only add strings: {srcs}')

    # --------------------
    @property
    def source(self):
        return self._src_files

    # --------------------
    def set_build_dir(self, build_dir):
        self._build_dir = build_dir

    # --------------------
    @property
    def build_dir(self):
        return self._build_dir

    # --------------------
    def _writeln(self, line):
        self._lines.append(line)
