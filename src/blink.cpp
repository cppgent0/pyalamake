#include <Arduino.h>

#include "Servo.h"
#include "common.h"

unsigned long delaycount;
unsigned long flashcount;

// --------------------
void setup()
{
    // not used, just for testing for naming/using an Arduino library
    static Servo* servo = new Servo();
    servo->attach(A0);
    servo->detach();

    // initialize the digital pin as an output.
    // Pin 13 has an LED connected on most Arduino boards:
    pinMode(13, OUTPUT);

    // randomize the delays between flashes and the number of flashes
    // these will change every upload
    uint32_t seed = get_seed(A0);
    randomSeed(seed);

    // delay between flashes: 0 to 255 ms
    delaycount = random() & 0x0FF;
    // number of flashes: 0 - 15 times
    flashcount = random() & 0x0F;
}

// --------------------
// blink the LED rapidly for about a second
// turn it off for a full second
// and repeat
void loop()
{
    // set the pin high which turns on the LED and then wait a bit
    digitalWrite(13, HIGH);
    delay(delaycount);

    // do a turn on/turn off cycle N times
    // each cycle takes about 50 + 50 = 100ms
    for (unsigned long i = 0; i < flashcount; ++i) {
        // set the pin low which turns off the LED and then wait a bit
        digitalWrite(13, LOW);
        delay(delaycount);

        // turn on the LED and wait
        digitalWrite(13, HIGH);
        delay(delaycount);
    }

    // ensure the LED off
    digitalWrite(13, LOW);

    // wait for a second
    delay(1000);
}
