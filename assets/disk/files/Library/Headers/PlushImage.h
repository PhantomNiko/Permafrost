#ifndef WINTER_PLUSH_IMAGE_H
#define WINTER_PLUSH_IMAGE_H

/* Shared RGBA image layout used by the window and image decoding interfaces. */
struct PlushImage {
	int width;
	int height;
	unsigned char* pixels;
	int reflectivityWidth;
	int reflectivityHeight;
	unsigned char* reflectivity;
};

#endif
