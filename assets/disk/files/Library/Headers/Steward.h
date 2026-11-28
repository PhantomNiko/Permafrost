#ifndef WINTERBOOT_STEWARD_H
#define WINTERBOOT_STEWARD_H

#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

#define STEWARD_VERSION 1u

/* WinterShell flattens an array as one CSV record and a keyed table as a
	* header record followed by one value record. For an array, targetVariable is
	* a one-based decimal field number. For a table, targetVariable is a header
	* name. Quoted fields, doubled quotes, commas and embedded line endings follow
	* RFC 4180 rules. The output is cleared and zero is returned for malformed
	* CSV, a missing variable, or an undersized destination. */
uint32_t steward_csv_get_variable(
	const char* csv,
	const char* targetVariable,
	char* outValue,
	uint32_t outValueCapacity);

/* Exchange strings with the global WinterShell environment. Set accepts a
	* simple identifier and quotes the value as data. The encoded assignment must
	* fit WinterShell's 319-byte immediate expression, and the escaped string,
	* including quotes, is limited to 255 bytes. Get clears the destination and
	* returns zero for a missing/non-string value or insufficient capacity. */
uint32_t steward_shell_set_string(const char* name, const char* value);
uint32_t steward_shell_get_string(const char* name, char* outValue, uint32_t capacity);

/* Write a borrowed, zero-terminated C string followed by a newline. */
uint32_t steward_console_write_line(const char* text);

#ifdef __cplusplus
}
#endif

#endif
