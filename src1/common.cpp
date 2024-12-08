#include <Arduino.h>

#include "common.h"

// --------------------
// calculate a 32 bit seed from 4 reads from analog pin
// use a hash algorithm to mix/combine the reads into a "more random" value
// see https://arrizza.com/arduino-32-bit-random
uint32_t get_seed(const uint8_t pin)
{
    uint32_t seed = 0;
    for (int i = 0; i < 4; ++i) {
        seed += analogRead(pin);
        seed += (seed << 10);
        seed ^= (seed >> 6);
    }
    seed += (seed << 3);
    seed ^= (seed >> 11);
    seed += (seed << 15);
    return seed;
}
