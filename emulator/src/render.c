#include "render.h"

/* Generic geometry-only demo. One bit per pixel, MSB first, white = 1.
 * This is a deliberately synthetic framebuffer, not a physical LCD driver. */
void render(uint8_t *frame) {
    for (unsigned y = 0; y < HEIGHT; ++y) {
        for (unsigned byte = 0; byte < STRIDE; ++byte) {
            uint8_t value = 0;
            for (unsigned bit = 0; bit < 8; ++bit) {
                unsigned x = 8 * byte + bit;
                unsigned border = x == 3 || x == 172 || y == 3 || y == 172;
                unsigned bands = y >= 12 && y < 28 && x >= 12 && x < 164
                              && ((x - 12) / 19u) % 2u == 0;
                unsigned grid = x >= 16 && x < 160 && y >= 38 && y < 134
                             && (((x - 16) / 12u + (y - 38) / 12u) % 2u == 0);
                unsigned ruler = y >= 146 && y < 164 && x >= 16 && x < 160
                              && ((x - 16) % 12u < 2u || y == 162);
                if (border || bands || grid || ruler) value |= (uint8_t)(0x80u >> bit);
            }
            frame[y * STRIDE + byte] = value;
        }
    }
}
