/* Permafrost recovered source; Pooka's Free Software License. */
#pragma once
#include "support.h"
#include "support.h"
extern unsigned char pf_module_state[];
void _Unwind_Resume(void);
#define recovered_10002d7c _Unwind_Resume
typedef struct { uint32_t words[10]; } pf_winterscript_file_result;
extern pf_winterscript_file_result _ZN12WinterScript17runScriptFilePathERKN2wm6stringE(void *vm,void *path);
__attribute__((used,noinline)) static void pf_command_result_10002d88(void *out,void *vm,void *path){ pf_winterscript_file_result value=_ZN12WinterScript17runScriptFilePathERKN2wm6stringE(vm,path);__builtin_memcpy(out,&value,sizeof value);}
#define recovered_10002d88 pf_command_result_10002d88
void _ZN12WinterScript9runScriptERKN2wm6stringE(long param_1,undefined8 *param_2);
#define recovered_10002d94 _ZN12WinterScript9runScriptERKN2wm6stringE
void * _ZN12WinterScriptC1Ev(void *vm);
#define recovered_10002da0 _ZN12WinterScriptC1Ev
void _ZSt9terminatev(void);
#define recovered_10002dac _ZSt9terminatev
void _ZdlPv(void *param_1);
#define recovered_10002db8 _ZdlPv
void * _Znwm(ulong param_1);
#define recovered_10002dc4 _Znwm
long __cxa_begin_catch(long param_1);
#define recovered_10002dd0 __cxa_begin_catch
void __cxa_end_catch(void);
#define recovered_10002ddc __cxa_end_catch
void wm_lua_flush_output(void);
#define recovered_10002de8 wm_lua_flush_output
bool wm_lua_readline(long param_1,long param_2,undefined8 param_3,undefined8 param_4);
#define recovered_10002df4 wm_lua_readline
void wm_lua_write(char *param_1,long param_2);
#define recovered_10002e00 wm_lua_write
void wm_lua_writeline(void);
#define recovered_10002e0c wm_lua_writeline
#define INFINITY (__builtin_huge_valf())
static double pf_unsigned_integer_part(double value){if(!(value>0.0))return 0.0;if(value>=18446744073709551616.0)return 18446744073709551616.0;return (double)(uint64_t)value;}
extern uint8_t pf_module_state[];
undefined8 recovered_100006d0(int param_1,long param_2);
void recovered_10000d08(void);
void recovered_10000d2c(long param_1);
void recovered_10000d40(long param_1);
void recovered_10000d50(long param_1);
ulong recovered_10000d70(undefined8 *text,char needle,ulong start);
long * recovered_10000da8(long *param_1,undefined8 *param_2,ulong param_3,ulong param_4);
bool recovered_10000de4(undefined8 *param_1,byte *param_2);
long * recovered_10000e94(long *param_1,long *param_2);
long * recovered_10000ed8(long *param_1,long param_2);
void recovered_10000f1c(long *param_1,long param_2,ulong param_3);
long recovered_10001004(long param_1);
undefined8 recovered_10001028(long *param_1,long param_2,long *param_3);
void recovered_10001074(long *param_1);
void recovered_100010ac(long *param_1,ulong param_2);
undefined8 * recovered_10001124(undefined8 *param_1,long param_2,ulong param_3);
char * recovered_10001158(long capacity);
ulong recovered_10001174(long *param_1,char param_2,ulong param_3);
bool recovered_100011a8(undefined8 *param_1,char *param_2);
bool recovered_100011f8(char *param_1,long param_2,char *param_3,long param_4);
undefined8 * recovered_10001230(undefined8 *param_1);
void recovered_10001258(undefined8 *param_1);
long * recovered_10001280(long *param_1,undefined4 *param_2);
void recovered_10001628(long *param_1,char *param_2);
void recovered_10001674(undefined8 *param_1,uint param_2);
long * recovered_100016d0(long *param_1,float param_2);
long * recovered_100016d8(long *param_1,undefined8 *param_2);
void recovered_100016f0(long *param_1,undefined8 *param_2,undefined8 *param_3);
void recovered_1000173c(long *param_1,undefined8 *param_2,long param_3);
uint128 recovered_10001788(byte *param_1,byte *param_2,uint param_3,uint param_4);
long * recovered_10001854(long *param_1,double param_2);
void recovered_10001a10(long *param_1,undefined1 param_2);
void recovered_10001a74(undefined8 *param_1,ulong param_2);
uint128 recovered_10001ad0(ulong param_1,ulong param_2,ulong param_3,uint param_4);
long * recovered_10001b88(long *param_1,undefined8 *param_2);
long * recovered_10001bc8(long *param_1,ulong param_2);
long * recovered_10001cb4(long *param_1,long param_2,ulong param_3);
long * recovered_10001d98(long *param_1,long param_2);
long * recovered_10001dcc(long *param_1);
long * recovered_10001dfc(long *param_1,long *param_2);
long * recovered_10001e08(long *param_1,long *param_2);
long * recovered_10001e18(long *param_1,long *param_2);
long * recovered_10001e2c(long *param_1,long *param_2);
void recovered_10001e40(long param_1,long *param_2);
undefined8 * recovered_10001e50(undefined8 *param_1);
void recovered_10001e7c(long param_1,long *param_2);
void recovered_10001e8c(long param_1,long *param_2);
void recovered_10001ea0(long param_1,long *param_2);
void recovered_10001eb4(long *param_1);
void recovered_10001f1c(long param_1,long *param_2);
void recovered_10001f30(long *param_1);
void recovered_10001f98(long param_1,long *param_2);
void recovered_10001fac(long *param_1);
void recovered_10002014(long *param_1);
ulong recovered_1000207c(undefined8 *text,char *needle,ulong count,ulong start);
ulong recovered_100020b4(long *param_1,char *param_2,ulong param_3,ulong param_4);
undefined8 * recovered_10002118(undefined8 *param_1);
long * recovered_100021e8(long *param_1);
void recovered_10002214(long *param_1);
void recovered_10002268(long *param_1);
long * recovered_100022d0(long *param_1);
void recovered_100022fc(long *param_1);
undefined8 * recovered_1000234c(undefined8 *param_1);
long * recovered_1000237c(long *param_1);
void recovered_100023a8(long *param_1);
undefined8 * recovered_100023f8(undefined8 *param_1);
long * recovered_10002420(long *param_1);
void recovered_10002450(long *param_1);
void recovered_1000249c(long *param_1);
undefined8 * recovered_100024e8(undefined8 *param_1);
long * recovered_10002518(long *param_1);
void recovered_10002544(long *param_1);
undefined8 * recovered_10002598(undefined8 *param_1);
long * recovered_100025c0(long *param_1);
undefined8 * recovered_100025f0(undefined8 *param_1);
long * recovered_10002620(long *param_1);
void recovered_1000264c(long *param_1);
long * recovered_100026a0(long *param_1);
long * recovered_100026f0(long *param_1);
void recovered_1000271c(long *param_1);
void recovered_10002770(long *param_1);
void recovered_100027bc(long *param_1);
undefined8 * recovered_10002824(undefined8 *param_1);
undefined8 * recovered_10002850(undefined8 *param_1);
long * recovered_10002880(long *param_1);
void recovered_100028ac(long *param_1);
long * recovered_100028fc(long *param_1);
void recovered_10002928(long *param_1);
undefined8 * recovered_1000297c(undefined8 *param_1);
long * recovered_100029a8(long *param_1);
void recovered_100029d4(long *param_1);
long * recovered_10002a28(long *param_1);
void recovered_10002a54(long *param_1);
undefined8 * recovered_10002aa4(undefined8 *param_1);
undefined8 * recovered_10002acc(undefined8 *param_1);
long * recovered_10002afc(long *param_1);
void recovered_10002b28(long *param_1);
undefined8 * recovered_10002b78(undefined8 *param_1);
undefined8 * recovered_10002bac(undefined8 *param_1);
long * recovered_10002bd8(long *param_1);
void recovered_10002c04(long *param_1);
undefined8 * recovered_10002c58(undefined8 *param_1);
long * recovered_10002c88(long *param_1);
void recovered_10002cb4(long *param_1);

/* Original analysis identifiers for manual recovery units. */
