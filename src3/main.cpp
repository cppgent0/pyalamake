#include "cpip/logger/logger.h"
#include <chrono>
#include <random>
#include <thread>

static uint32_t get_random();
using engine = std::mt19937;

int main(int argc, char** argv)
{
    Logger log = Logger();
    log.start("starting app");

    std::random_device os_seed;
    const uint32_t seed = os_seed();
    engine generator(seed);
    std::uniform_int_distribution<uint32_t> distribute(1, 1000);

    for (int count = 0; count < 10; ++count) {
        if (argc < 2) {
            log.line("Hello World %d", count);
        } else {
            log.line("Hello %s", argv[1]);
        }
        uint32_t rndm = distribute(generator);
        std::this_thread::sleep_for(std::chrono::milliseconds(rndm));
    }
    log.ok("done");

    return 0;
}