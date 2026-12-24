#include "render.h"

/* Synthetic per-byte port: a marker 0xA5, zero-based row index,
 * then 22 pixel bytes. These are NOT actual MLCD bus commands.
 * Both address and packet format belong exclusively to this emulator. */
#define MODEL_PORT (*(volatile uint8_t *)0x40000000u)
__attribute__((section(".entry"), used))
void entry(uint8_t *frame) {
    render(frame);
    for (unsigned y = 0; y < HEIGHT; ++y) {
        MODEL_PORT = 0xA5u;
        MODEL_PORT = (uint8_t)y;
        for (unsigned i = 0; i < STRIDE; ++i) {
            MODEL_PORT = frame[y * STRIDE + i];
        }
    }
}
