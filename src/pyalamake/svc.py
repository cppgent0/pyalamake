# --------------------
## holds singletons and global values
class svc:  # pylint: disable=invalid-name
    ## holds reference to logger
    log = None

    ## holds global information
    gbl = None

    ## holds OS Abstraction Layer
    osal = None

    ## holds common OS commands
    pyosal = None

    # --------------------
    ## abort the current script.
    # Note: do not use logging here since it may fail to write correctly
    #
    # @param msg  (optional) message to display
    # @return does not return
    @classmethod
    def abort(cls, msg='abort occurred, exiting'):
        if svc.log:
            svc.log.save()

        if svc.pyosal:
            svc.pyosal.abort(msg)
        else:
            import sys

            print(f'ABRT {msg}')
            sys.stdout.flush()
            sys.stdout.buffer.flush()
            sys.exit(1)
