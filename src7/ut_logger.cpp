#include <gtest/gtest.h>

#define private public
#include "cpip/logger/logger.h"


// ---------------------
TEST(test1, simple)
{
    auto log = Logger();
    log.ut_clear();
    log.ut_set_mode();

    log.start("test start");
    const std::vector<std::string> lines = log.ut_lines();
    int i = 0;
    EXPECT_EQ("==== test start", lines.at(i++));
    EXPECT_EQ(i, lines.size());
}
