#pragma once

#include <stdbool.h>

// You can ignore reflectivity values those are a result of the Permafrost kernel being a fork of the Zastruga game enigne
typedef void* TundraWindowHandle;
struct PlushImage {
	int width;
	int height;
	unsigned char* pixels;
	int reflectivityWidth;
	int reflectivityHeight;
	unsigned char* reflectivity;
};

#ifdef __cplusplus
extern "C" {
#endif

TundraWindowHandle createWindow(const char* title, int width, int height);
void destroyWindow(TundraWindowHandle window);
void updateWindow(TundraWindowHandle window);
bool windowShouldClose(TundraWindowHandle window);
void clearWindow(TundraWindowHandle window, unsigned char r, unsigned char g, unsigned char b);
void setWindowTitle(TundraWindowHandle window, const char* title);
void pushImage(TundraWindowHandle window, const struct PlushImage* image);
void getMousePosition(TundraWindowHandle window, int* x, int* y);
bool getMouseButtonState(TundraWindowHandle window, int button);
void updateKeyboardState(void);
void* macos_font_load(const char* path, float fontSize);
struct PlushImage* macos_font_render(void* font, const char* text, int r, int g, int b, double a);
void macos_font_free(void* font);
struct PlushImage* tundra_image_create(int width, int height, unsigned char r, unsigned char g, unsigned char b, unsigned char a);
void tundra_image_set_pixel(struct PlushImage* image, int x, int y, unsigned char r, unsigned char g, unsigned char b, unsigned char a);
void tundra_image_blit(struct PlushImage* destination, const struct PlushImage* source, int x, int y);
void tundra_image_free(struct PlushImage* image);
struct PlushImage* tundra_font_render_default(const char* text, unsigned int scale, int r, int g, int b, unsigned char a);
void* tundra_font_load_system(float fontSize);
int tundra_window_read_character(TundraWindowHandle window);
void tundra_window_get_mouse_position(TundraWindowHandle window, int* x, int* y);
bool tundra_window_set_mode(TundraWindowHandle window, unsigned int mode, unsigned int effectRange);
bool tundra_window_set_clear_background(TundraWindowHandle window);
bool tundra_window_mouse_pressed(TundraWindowHandle window, int button);
struct PlushImage* winter_png_load_file(const char* path);
void winter_png_free_image(struct PlushImage* image);

#ifdef __cplusplus
}
#endif
