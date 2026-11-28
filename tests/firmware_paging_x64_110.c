/* Test page-table ownership, device holes and high framebuffer aliases.
 * Pooka's Free Software License. No privileged instructions are executed. */
#include <assert.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include "../recovery/in-progress/firmware/uefi/common/paging.h"
#define ADDRESS_MASK 0x000ffffffffff000ULL
static uint64_t lookup(uint64_t *table,unsigned levels,uint64_t address){
    for(unsigned level=levels;level;--level){
        uint64_t value=table[(address>>(12+9*(level-1)))&511];
        if(!(value&1))return 0;
        if(level==1 || (level<=3 && (value&128))){
            uint64_t mask=(1ULL<<(12+9*(level-1)))-1;
            return (value&ADDRESS_MASK&~mask)|(address&mask);
        }
        table=(uint64_t *)(uintptr_t)(value&ADDRESS_MASK);
    }
    return 0;
}
int main(void){
    for(unsigned levels=4;levels<=5;levels++){
        uint8_t *original=aligned_alloc(4096,8*4096);
        uint8_t *pool=aligned_alloc(4096,0x100000),*cursor=pool;
        assert(original && pool);memset(original,0,8*4096);memset(pool,0xa5,0x100000);
        uint64_t *root=(uint64_t *)original,*table=root;
        for(unsigned level=levels;level>3;--level){
            uint64_t *next=(uint64_t *)((uint8_t *)table+4096);
            table[0]=(uintptr_t)next|0x23;table=next;
        }
        table[0]=0x83;table[1]=0x40000083;
        uint8_t saved[8*4096];memcpy(saved,original,sizeof(saved));
        uint64_t *copy=paging_copy(root,levels,&cursor,pool+0x100000);
        assert(copy && copy!=root && !memcmp(original,saved,sizeof(saved)));
        assert(lookup(copy,levels,0x12345678)==0x12345678);
        assert(paging_identity_devices(copy,levels,&cursor,pool+0x100000));
        for(uint64_t a=0x80000000;a<0x100000000;a+=0x200000){
            assert(lookup(copy,levels,a+0x1234)==a+0x1234);
        }
        uint64_t physical=0x80000123,length=1280*800*4;
        assert(paging_framebuffer(copy,levels,&cursor,pool+0x100000,physical,length));
        uint64_t virtual_base=0xffff900000000123ULL;
        for(uint64_t offset=0;offset<length;offset+=4096){
            assert(lookup(copy,levels,virtual_base+offset)==physical+offset);
        }
        assert(lookup(copy,levels,virtual_base+length-1)==physical+length-1);
        assert(!memcmp(original,saved,sizeof(saved)));
        for(uint8_t *p=cursor;p<pool+0x100000;p++)assert(*p==0xa5);
        uint8_t *empty=cursor;assert(!paging_copy(root,levels,&empty,empty));
        assert(!paging_framebuffer(copy,levels,&empty,empty,0x80000000,0x4000000));
        free(pool);free(original);
    }
    return 0;
}
