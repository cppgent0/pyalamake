import os

from .svc import svc


# --------------------
class ListParam:
    # --------------------
    def __init__(self, tag, parm_type, parent,
                 filter_fn, accum_fn):
        self._tag = tag
        self._parm_type = parm_type
        self._parent = parent
        self._parent_name = self._parent.__class__.__name__
        self._filter_fn = filter_fn
        self._accum_fn = accum_fn

        if self._parm_type not in ['string', 'path']:
            svc.abort(f'ListParm {tag}: unknown type "{parm_type}"')

        self._values = []

        # define function (property) to return current values
        if getattr(self._parent, self._tag, None) is None:
            setattr(self._parent, self._tag, self.values)
        else:
            svc.abort(f'ListParm {tag}: property {self._tag} already exists on class {self._parent_name}')

        # define function to add values
        fn = f'add_{self._tag}'
        if getattr(self._parent, fn, None) is None:
            setattr(self._parent, fn, self.update)
        else:
            svc.abort(f'ListParm {tag}: function {fn}() already exists on class {self._parent_name}')

    # --------------------
    @property
    def values(self):
        return self._values

    # --------------------
    def update(self, vals):
        if isinstance(vals, list):
            pass
        elif isinstance(vals, str):
            # convert to a list
            vals = [vals]
        else:
            svc.abort(f'{self._tag}: can only add strings: {vals}')

        for val in vals:
            if not isinstance(val, str):
                svc.abort(f'{self._tag}: accepts only str or list of str, {val} is {type(val)}')

            # user can add an empty entry
            if val == '':
                continue

            # if value matches filter, then don't add
            if self._filter_fn and self._filter_fn(val):
                continue

            if self._parm_type == 'path':
                updated_val = os.path.expanduser(val)
            else: # parm_type == 'string'
                updated_val = val
            updated_val = os.path.normpath(updated_val)

            if updated_val in self._values:
                svc.log.line(f'{self._tag}: {val} is already added: {self._values}')
                continue

            self._values.append(updated_val)

        if self._accum_fn:
            self._accum_fn()
