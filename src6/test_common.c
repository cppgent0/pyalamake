#include "common.h"
#include <stdio.h>
#include <stdint.h>

// --------------------
static void run_gcd(int32_t a, int32_t b)
{
    int32_t val = gcd(a, b);
    printf("gcd of %d and %d is %d\n", a, b, val);
}

// --------------------
int main(int argc, char** argv)
{
    printf("testing gcd\n");

    for (int32_t a = -1; a < 9; ++a) {
        for (int32_t b = 0; b < 12; b += 3) {
            run_gcd(a, b);
        }
    }

    return 0;
}