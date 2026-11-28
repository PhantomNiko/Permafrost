#ifndef AMUR_STARTER_STEWARD_SHELL_H
#define AMUR_STARTER_STEWARD_SHELL_H

unsigned int steward_shell_set_string(const char* name, const char* value);
unsigned int steward_shell_get_string(const char* name, char* outValue, unsigned int capacity);

#endif
