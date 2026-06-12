from dataclasses import dataclass

from .svc import svc


# --------------------
## info for the OpenGL package
class PackageOpengl:
    # --------------------
    ## return info about the pkgname
    #
    # @param pkgname  the name of the package; default: opengl
    # @return ref to OpenGl info
    def find(self, pkgname):
        svc.log.line(f'finding package: {pkgname}')

        if svc.pyosal.os_name == 'ubuntu':
            #
            @dataclass
            class OpenGl:
                include_dir = '/usr/include'
                link_libs = ['glut', 'GLU', 'GL']
                link_dir = []  # not needed
                link_options = []  # not needed

        elif svc.pyosal.os_name == 'macos':
            # TODO use this for include_dir: brew --prefix freeglut
            @dataclass
            class OpenGl:
                include_dir = []
                link_libs = []
                link_dir = []
                link_options = [
                    '-framework GLUT',
                    '-framework OpenGL',
                ]

        else:
            # for MSYS2
            @dataclass
            class OpenGl:
                include_dir = []
                link_libs = ['freeglut', 'opengl32', 'glu32', 'gdi32', 'winmm']
                link_dir = []  # not needed
                link_options = []  # not needed

        return OpenGl
