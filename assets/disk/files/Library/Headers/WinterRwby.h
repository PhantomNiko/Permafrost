#ifndef WINTER_RWBY_C_H
#define WINTER_RWBY_C_H

#include <stdbool.h>

#ifdef __cplusplus
extern "C" {
#endif

typedef struct WinterRwbyContext WinterRwbyContext;

/* Keep one context for a REPL so assignments survive subsequent evaluations. */
WinterRwbyContext* WinterRwbyCreate(void);
void WinterRwbyDestroy(WinterRwbyContext* context);
bool WinterRwbyEvaluate(WinterRwbyContext* context, const char* source);
bool WinterRwbyRunFile(WinterRwbyContext* context, const char* path);
bool WinterRwbyResultIsNil(const WinterRwbyContext* context);

/* Both strings are borrowed until the next evaluation or destruction. */
const char* WinterRwbyResult(const WinterRwbyContext* context);
const char* WinterRwbyLastError(const WinterRwbyContext* context);

#ifdef __cplusplus
}
#endif

#endif
