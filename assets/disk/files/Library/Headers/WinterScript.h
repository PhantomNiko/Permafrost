#ifndef WINTER_SCRIPT_C_H
#define WINTER_SCRIPT_C_H

#include <stdbool.h>

#ifdef __cplusplus
extern "C" {
#endif

typedef struct WinterScriptContext WinterScriptContext;
typedef void (*WinterScriptInputFunction)(const char* input);

/* Each context owns its interpreter, variables, functions and last error. */
WinterScriptContext* WinterScriptCreate(void);
void WinterScriptDestroy(WinterScriptContext* context);

/* The callback receives one value converted with WinterScript's toString().
 * Its input is borrowed for the duration of the call. The script result is nil.
 * The callback must remain available until the context is destroyed. */
bool WinterScriptRegisterInputFunction(WinterScriptContext* context,
	const char* name, WinterScriptInputFunction function);
bool WinterScriptRun(WinterScriptContext* context, const char* source);
bool WinterScriptRunFile(WinterScriptContext* context, const char* path);

/* Borrowed until the next operation on this context or its destruction. */
const char* WinterScriptLastError(const WinterScriptContext* context);

#ifdef __cplusplus
}
#endif

#endif
