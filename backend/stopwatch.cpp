#include "stopwatch.h"
#include <chrono>

using steady_clock_t = std::chrono::steady_clock;
using time_point_t = std::chrono::time_point<steady_clock_t>;

static bool running = false;
static long long accumulated_ms = 0;
static time_point_t start_time;

void sw_start() {
    if (!running) {
        running = true;
        start_time = steady_clock_t::now();
    }
}

void sw_stop() {
    if (running) {
        running = false;
        auto now = steady_clock_t::now();
        accumulated_ms += std::chrono::duration_cast<std::chrono::milliseconds>(now - start_time).count();
    }
}

void sw_reset() {
    running = false;
    accumulated_ms = 0;
}

long long sw_get_elapsed_ms() {
    if (running) {
        auto now = steady_clock_t::now();
        return accumulated_ms + std::chrono::duration_cast<std::chrono::milliseconds>(now - start_time).count();
    }
    return accumulated_ms;
}
