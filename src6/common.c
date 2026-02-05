#include "common.h"

#include <stdint.h>

// --------------------
// Function to calculate GCD using the iterative Euclidean Algorithm
uint32_t gcd(int32_t a, int32_t b)
{
    // Ensure inputs are non-negative. If negative, take absolute value.
    // GCD is usually defined for positive integers.
    if (a < 0)
        a = -a;
    if (b < 0)
        b = -b;

    // Handle edge case where one number is zero
    if (a == 0)
        return b;
    if (b == 0)
        return a;

    // Euclidean Algorithm: gcd(a, b) = gcd(b, a % b)
    while (b != 0) {
        int32_t temp = b;
        b = a % b;
        a = temp;
    }
    return a;
}