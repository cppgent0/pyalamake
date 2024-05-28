#include "mock_arduino.h"
#include "gtest/gtest.h"

#include "../src/version.h"
#include "../src2/blink.cpp"

// ---------------------
TEST(test1, version)
{
    ASSERT_STREQ("0.0.1", version);
}

// --------------------
TEST(setup, simple)
{
    mock_init();
    setup();
    EXPECT_EQ(2, flashcount);
    EXPECT_EQ(255, delaycount);
}

// ---------------------
int main(int argc, char** argv)
{
    testing::InitGoogleTest(&argc, argv);
    return RUN_ALL_TESTS();
}