#include "mock_arduino.h"
#include "gtest/gtest.h"

#include "../src1/version.h"
#include "../src2/blink.cpp"

// ---------------------
TEST(test1, version)
{
    ASSERT_STREQ("0.0.1", version);
}

// --------------------
TEST(setup, bounce1)
{
    mock_init();
    setup();
    EXPECT_EQ(2, flashcount);
    EXPECT_EQ(255, delaycount);

    // initially set the pin to low
    int i = 0;
    EXPECT_EQ(0, mock_values.digital_write[i++]);
    EXPECT_EQ(i, mock_values.digital_posn);

    // should bounce pin to high then back to low, twice
    loop();
    // initial low
    EXPECT_EQ(1, mock_values.digital_write[i++]);
    EXPECT_EQ(0, mock_values.digital_write[i++]);
    EXPECT_EQ(1, mock_values.digital_write[i++]);
    EXPECT_EQ(0, mock_values.digital_write[i++]);
    EXPECT_EQ(i, mock_values.digital_posn);
}

// uncomment if not using library gtest_main
// // ---------------------
// int main(int argc, char** argv)
// {
//     testing::InitGoogleTest(&argc, argv);
//     return RUN_ALL_TESTS();
// }
