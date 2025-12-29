import os

from .path_handle import PathHandle
from .svc import svc


# --------------------
class MakefileVariables:
    # --------------------
    def __init__(self):
        self._variables = {}
        home = os.path.expanduser('~')
        home = home.replace('\\', '/')
        self._variables['HOME'] = home

    # --------------------
    @property
    def variables(self):
        return self._variables

    # --------------------
    def generator(self):
        return (
            (key, value)
            for key, value in self._variables.items()
        )

    # --------------------
    def set_get(self, name, val):
        self.set(name, val)
        return self.get_use(name)

    # --------------------
    def set(self, name, val):
        if not isinstance(val, PathHandle):
            val = PathHandle(val).fixed
        if name in self._variables and self._variables[name] != val:
            svc.log.warn(f'set: Makefile variable: {name} changed:')
            svc.log.warn(f'   was: "{self._variables[name]}"')
            svc.log.warn(f'    to: "{val}"')
        self._variables[name] = val

    # --------------------
    def get_use(self, name):
        if name not in self._variables:
            svc.log.warn(f'get_use: Makefile variable: {name} not in current list')
        return f'$({name})'

    # --------------------
    def get_value(self, name):
        if name not in self._variables:
            svc.log.warn(f'get_value: Makefile variable: {name} not in current list')
            return ''
        return self._variables[name]

    # --------------------
    def unfix_path(self, path):
        for variable, val in self._variables.items():
            path = path.replace(f'$({variable})', val)
        home = os.path.expanduser('~')
        path = path.replace('$(HOME)', home)
        path = path.replace('//', '/')
        return path
