#pragma once

#include <stdbool.h>
#include "PlushImage.h"

#ifdef __cplusplus
extern "C" {
#endif

typedef void* TundraWindowHandle;
typedef TundraWindowHandle MetalWindowHandle;

extern bool keyreturn;
extern bool keyup;
extern bool keydown;
extern bool keyleft;
extern bool keyright;
extern bool keya;
extern bool keyb;
extern bool keyc;
extern bool keyd;
extern bool keye;
extern bool keyf;
extern bool keyg;
extern bool keyh;
extern bool keyi;
extern bool keyj;
extern bool keyk;
extern bool keyl;
extern bool keym;
extern bool keyn;
extern bool keyo;
extern bool keyp;
extern bool keyq;
extern bool keyr;
extern bool keys;
extern bool keyt;
extern bool keyu;
extern bool keyv;
extern bool keyw;
extern bool keyx;
extern bool keyy;
extern bool keyz;
extern bool key1;
extern bool key2;
extern bool key3;
extern bool key4;
extern bool key5;
extern bool key6;
extern bool key7;
extern bool key8;
extern bool key9;
extern bool key0;
extern bool keyminus;
extern bool keyperiod;
extern bool keyback;
extern bool keydelete;
extern bool keyspace;
extern char keylastchar;

MetalWindowHandle createWindow(const char* title, int width, int height);
void closeWindow(MetalWindowHandle window);
void destroyWindow(MetalWindowHandle window);
const char* getWindowTitle(MetalWindowHandle window);
void getWindowSize(MetalWindowHandle window, int* width, int* height);
void setWindowSize(MetalWindowHandle window, int width, int height);
void setWindowTitle(MetalWindowHandle window, const char* title);
void pushImage(MetalWindowHandle window, const struct PlushImage* image);
void updateWindow(MetalWindowHandle window);
bool windowShouldClose(MetalWindowHandle window);
void clearWindow(MetalWindowHandle window, unsigned char r, unsigned char g, unsigned char b);
struct PlushImage* captureWindow(MetalWindowHandle window);
void getMousePosition(MetalWindowHandle window, int* x, int* y);
bool getMouseButtonState(MetalWindowHandle window, int button);
void updateKeyboardState(void);
void consumeKeyboardState(void);
void setTouchBarButtonText(MetalWindowHandle window, int button, const char* text);
void setTouchBarButtonImage(MetalWindowHandle window, int button, const struct PlushImage* image);
bool getTouchBarButtonState(MetalWindowHandle window, int button);
void clearTouchBar(MetalWindowHandle window);
bool baremetal_save_raw_image(const char* path, const unsigned char* rgbaPixels, int width, int height);
unsigned char* baremetal_load_raw_image(const char* path, int* outWidth, int* outHeight);

void* macos_font_load(const char* fontPath, float fontSize);
void macos_font_resize(void* fontHandle, float newSize);
struct PlushImage* macos_font_render(void* fontHandle, const char* utf8Text, int r, int g, int b, double a);
void macos_font_free(void* fontHandle);

/* Owned RGBA images. A zero alpha leaves the desktop visible in a clear window. */
struct PlushImage* tundra_image_create(int width, int height, unsigned char r, unsigned char g, unsigned char b, unsigned char a);
void tundra_image_set_pixel(struct PlushImage* image, int x, int y, unsigned char r, unsigned char g, unsigned char b, unsigned char a);
void tundra_image_blit(struct PlushImage* destination, const struct PlushImage* source, int x, int y);
void tundra_image_free(struct PlushImage* image);
/* The default bitmap face and the desktop face selected by TundraFont. */
struct PlushImage* tundra_font_render_default(const char* text, unsigned int scale, int r, int g, int b, unsigned char a);
void* tundra_font_load_system(float fontSize);
/* After updateKeyboardState, drain characters, backspace (8), or return (13).
 * Zero ends the queue; the following update discards any unread characters. */
int tundra_window_read_character(MetalWindowHandle window);
/* Signed screen pointer coordinates relative to the drawable's top-left corner.
 * Unlike getMousePosition, positions outside the window are retained. */
void tundra_window_get_mouse_position(MetalWindowHandle window, int* x, int* y);
/* Compositor modes: 0 solid, 1 clear, 2 blur, 3 refract. */
bool tundra_window_set_mode(MetalWindowHandle window, unsigned int mode, unsigned int effectRange);
/* Transparent, shadow-free background with independent RGBA pixel alpha. */
bool tundra_window_set_clear_background(MetalWindowHandle window);
/* Consume a fresh button press, including clicks released between frames. */
bool tundra_window_mouse_pressed(MetalWindowHandle window, int button);

#ifdef __cplusplus
}
#endif
