#ifndef RESEARCH_RENDER_H
#define RESEARCH_RENDER_H
#include <stdint.h>
enum { WIDTH = 176, HEIGHT = 176, STRIDE = WIDTH / 8, FRAME_BYTES = STRIDE * HEIGHT };
void render(uint8_t *frame);
#endif
