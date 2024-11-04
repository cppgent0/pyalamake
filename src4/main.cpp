#include "cpip/logger/logger.h"


int main(int argc, char** argv)
{
    Logger log = Logger();
    log.start("test start");
    log.line("test line");
    log.ok("test ok");
    log.err("test err");
    log.bug("test bug");
    log.warn("test warn");
    log.dbg("test dbg");
    int lineno = 0;
    log.output(++lineno, "test output%d", lineno);
    log.output(++lineno, "test output%d", lineno);
    log.output(++lineno, "test output%d", lineno);
    log.output(++lineno, "test output%d", lineno);
    log.raw("test raw");

    return 0;
}