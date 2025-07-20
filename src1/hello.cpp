#include "version.h"
#include <iostream>

int main(int argc, char** argv)
{
    // uncomment to debug
    // std::cout << "DBG argc: " << argc << "\n";

    // usage:
    //    make hello-run             ; Hello World!, (from v0.0.1)
    //    make hello-run john        ; Hello john, (from v0.0.1)
    //    make hello-run -- --john   ; Hello --john, (from v0.0.1)
    //    make hello-run -- -john    ; Hello -john, (from v0.0.1)
    //    make hello-run -- arg1 arg2 -arg3 --arg4 ; multiple args should also work.
    // Note: using "=" in the args will cause a make failure; use direct call in that case:
    //    debug/hello arg1=22 arg2=23

    std::cout << "From C++: Hello ";
    if (argc < 2) {
        std::cout << "World";
    } else {
        std::cout << argv[1];
    }

    std::cout << "! (from v" << version << ")" << std::endl;

    for (int i = 0; i < argc; ++i) {
        std::cout << "arg[" <<  i << "] " << argv[i] << "\n";
    }

    return 0;
}