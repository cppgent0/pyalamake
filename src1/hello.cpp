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

    std::cout << "Hello ";
    if (argc < 2) {
        std::cout << "World";
    } else {
        std::cout << argv[1];
    }
    std::cout << "! (from v" << version << ")" << std::endl;
    return 0;
}