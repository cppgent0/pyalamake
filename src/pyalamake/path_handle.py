import os
import re

from .svc import svc


# --------------------
class PathHandle:
    # --------------------
    def __init__(self, path):
        self._raw = path

        home = os.path.expanduser('~')
        self._fixed = path
        self._fixed = self._fixed.replace('~', home)
        self._fixed = self._fixed.replace('\\', '/')
        self._fixed = self._fixed.replace('//', '/')

        self._embedded = self._fixed
        if svc.gbl.os_name == 'win':
            # convert "stuff/c:/xx" to stuff/c/xx
            # note: if the path starts with "c:/" then it is left as is
            # make can handle c:/abc/def format as long as it is at the start of the path
            # print(f'@@ in win1; {path}')
            m = re.search(r'(.*)/(.):/(.*)', self._fixed)
            if m:
                drive = m.group(2).lower()
                # print(f'@@ in win2; {path} "{m.group(1)}" "{m.group(2)}" "{m.group(3)}"')
                self._embedded = f'{m.group(1)}/{drive}/{m.group(3)}'
                self._fixed = self._embedded

    # --------------------
    @property
    def embedded(self):
        return self._embedded

    # --------------------
    @property
    def fixed(self):
        return self._fixed

    # --------------------
    @property
    def raw(self):
        return self._raw
