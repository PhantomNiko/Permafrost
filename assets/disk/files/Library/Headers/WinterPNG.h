#pragma once

#include "PlushImage.h"

#ifdef __cplusplus
extern "C" {
#endif

/* Owned RGBA images, compatible with TundraWindow's pushImage. */
struct PlushImage* winter_png_load_file(const char* path);
void winter_png_free_image(struct PlushImage* image);

#ifdef __cplusplus
}
#endif
