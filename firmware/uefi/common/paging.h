/* Native x64 page-table ownership and framebuffer aliasing.
 * Pooka's Free Software License. */
#pragma once
#include <stdint.h>
static uint64_t *paging_copy(uint64_t *source,unsigned level,uint8_t **cursor,uint8_t *end){
    if(*cursor+4096>end)return 0;
    uint64_t *out=(uint64_t *)*cursor;*cursor+=4096;
    for(unsigned i=0;i<512;i++){
        uint64_t value=source[i];
        if((value&1) && level>1 && !(value&0x80)){
            uint64_t *next=paging_copy((uint64_t *)(uintptr_t)(value&0x000ffffffffff000ULL),level-1,cursor,end);
            if(!next)return 0;
            value=(value&0xfff0000000000fffULL)|(uintptr_t)next;
        }
        out[i]=value;
    }
    return out;
}
static int paging_identity_devices(uint64_t *root,unsigned levels,uint8_t **cursor,uint8_t *end){
 for(uint64_t address=0x80000000ULL;address<0x100000000ULL;address+=0x200000){
  uint64_t *table=root;int covered=0;
  for(unsigned level=levels;level>2;--level){
   unsigned slot=(address>>(12+9*(level-1)))&511;
   uint64_t value=table[slot];
   if(value&0x80){covered=1;break;}
   if(!(value&1)){
    if(*cursor+4096>end)return 0;
    for(unsigned n=0;n<512;n++)((uint64_t *)*cursor)[n]=0;value=(uintptr_t)*cursor|3;*cursor+=4096;table[slot]=value;
   }
   table=(uint64_t *)(uintptr_t)(value&0x000ffffffffff000ULL);
  }
  unsigned slot=(address>>21)&511;
  if(!covered && !(table[slot]&1))table[slot]=address|0x9b;
 }
 return 1;
}
static int paging_framebuffer(uint64_t *root,unsigned levels,uint8_t **cursor,uint8_t *end,uint64_t physical,uint64_t bytes){
 uint64_t base=physical&~0xfffULL,virtual_base=0xffff900000000000ULL;
 bytes=(bytes+(physical&4095)+4095)&~4095ULL;
 for(uint64_t offset=0;offset<bytes;offset+=4096){
  uint64_t *table=root,address=virtual_base+offset;
  for(unsigned level=levels;level>1;--level){
   unsigned slot=(address>>(12+9*(level-1)))&511;uint64_t value=table[slot];
   if(!(value&1)){
    if(*cursor+4096>end)return 0;
    for(unsigned n=0;n<512;n++)((uint64_t *)*cursor)[n]=0;
    value=(uintptr_t)*cursor|3;*cursor+=4096;table[slot]=value;
   }
   if(value&0x80)return 0;
   table=(uint64_t *)(uintptr_t)(value&0x000ffffffffff000ULL);
  }
  table[(address>>12)&511]=(base+offset)|0x1b;
 }
 return 1;
}
