#pragma once

#ifdef __cplusplus
extern "C" {
#endif

void sw_start();
void sw_stop();
void sw_reset();
long long sw_get_elapsed_ms();

#ifdef __cplusplus
}
#endif
