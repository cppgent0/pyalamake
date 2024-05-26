#include <Arduino.h>

unsigned long delaycount;
unsigned long flashcount;

// --------------------
void setup()
{
    // initialize the digital pin as an output.
    // Pin 13 has an LED connected on most Arduino boards:
    pinMode(13, OUTPUT);

    // start with LED off
    digitalWrite(13, LOW);

    // delay between flashes: 0 to 255 ms
    delaycount = 255;
    // number of flashes: 0 - 15 times
    flashcount = 2;
}

// --------------------
// blink the LED rapidly for about a second
// turn it off for a full second
// and repeat
void loop()
{
    // do a turn on/turn off cycle N times
    // each cycle takes about 50 + 50 = 100ms
    for (unsigned long i = 0; i < flashcount; ++i) {
        // set the pin low which turns off the LED and then wait a bit
        digitalWrite(13, HIGH);
        delay(delaycount);

        // turn on the LED and wait
        digitalWrite(13, LOW);
        delay(delaycount);
    }

    // wait for a second
    delay(1000);
}
