#include "version.h"
#include <stdio.h>

int main(int argc, char** argv)
{
    // uncomment to debug
    // std::cout << "DBG argc: " << argc << "\n";

    // usage:
    //    make hello_c-run             ; From C: Hello World! (from v0.0.1); arg[0]=debug/hello_c
    //    make hello_c-run john        ; From C: Hello john!, (from v0.0.1)
    //    make hello_c-run -- --john   ; From C: Hello --john!, (from v0.0.1)
    //    make hello_c-run -- -john    ; From C: Hello -john!, (from v0.0.1)
    //    make hello_c-run -- arg1 arg2 -arg3 --arg4 ; multiple args should also work.
    // Note: using "=" in the args will cause a make failure; use direct call in that case:
    //    debug/hello_c arg1=22 arg2=23

    printf("From C: Hello ");
    if (argc < 2) {
        printf("World");
    } else {
        printf("%s", argv[1]);
    }

    printf("! (from v%s)\n", version);

    for (int i = 0; i < argc; ++i) {
        printf("arg[%d]=%s\n", i, argv[i]);
    }

    return 0;
}