/* Pooka's Free Software License. FDT discovery and recovered fw_cfg DMA wire ABI. */
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
static void fixture_select(uint16_t selector);
static void fixture_read(uint8_t *out,size_t bytes);
static int fixture_submit(volatile uint8_t *transfer);
#define PF_RAMFB_TEST 1
#define PF_RAMFB_SELECT fixture_select
#define PF_RAMFB_READ fixture_read
#define PF_RAMFB_SUBMIT fixture_submit
#include "../recovery/in-progress/firmware/uefi/common/loader.c"
static unsigned selected,position,submitted,failure;
static uint64_t expected_pixels;
static uint64_t read_be64(const uint8_t *p){return (uint64_t)be32(p)<<32|be32(p+4);}
static void fixture_select(uint16_t selector){selected=selector;position=0;}
static void fixture_read(uint8_t *out,size_t bytes){
 clear(out,bytes);
 if(selected==0){assert(bytes==4);copy(out,failure==1?"nope":"QEMU",4);}
 else if(selected==1){assert(bytes==4);out[0]=failure==2?0:2;}
 else{
  assert(selected==0x19);
  if(!position){assert(bytes==4);ramfb_be32(out,failure==3?4097:2);}
  else{assert(bytes==64);out[4]=0x12;out[5]=0x34;copy(out+8,position==2 && failure!=4?"etc/ramfb":"etc/other",10);}
  position++;
 }
}
static int fixture_submit(volatile uint8_t *transfer){
 const uint8_t *t=(const uint8_t *)transfer;assert(be32(t)==0x12340018 && be32(t+4)==28);
 const uint8_t *config=(const uint8_t *)(uintptr_t)read_be64(t+8);
 assert(read_be64(config)==expected_pixels && be32(config+8)==0x34325258 && !be32(config+12));
 assert(be32(config+16)==1280 && be32(config+20)==800 && be32(config+24)==5120);submitted++;return failure!=5;
}
static void word(uint8_t *fdt,unsigned *offset,uint32_t value){ramfb_be32(fdt+*offset,value);*offset+=4;}
static void property(uint8_t *fdt,unsigned *offset,unsigned name,const void *data,unsigned bytes){
 word(fdt,offset,3);word(fdt,offset,bytes);word(fdt,offset,name);copy(fdt+*offset,data,bytes);*offset=(*offset+bytes+3)&~3U;
}
static void device_tree(uint8_t *fdt,unsigned compatible_first){
 clear(fdt,512);unsigned offset=40;word(fdt,&offset,1);word(fdt,&offset,0);word(fdt,&offset,1);copy(fdt+offset,"fw-cfg",7);offset+=8;
 uint8_t reg[16]={0};ramfb_be64(reg,0x9020000);ramfb_be64(reg+8,24);
 if(compatible_first)property(fdt,&offset,4,"qemu,fw-cfg-mmio",17);
 property(fdt,&offset,0,reg,16);
 if(!compatible_first)property(fdt,&offset,4,"qemu,fw-cfg-mmio",17);
 word(fdt,&offset,2);word(fdt,&offset,2);word(fdt,&offset,9);
 unsigned strings=offset;copy(fdt+strings,"reg\0compatible",15);
 ramfb_be32(fdt,0xd00dfeed);ramfb_be32(fdt+4,strings+15);ramfb_be32(fdt+8,40);ramfb_be32(fdt+12,strings);ramfb_be32(fdt+32,15);ramfb_be32(fdt+36,strings-40);
}
int main(void){
 uint8_t fdt[512];
 for(unsigned order=0;order<2;order++){device_tree(fdt,order);assert(ramfb_fdt_registers(fdt)==0x9020000);}
 ramfb_be32(fdt,0);assert(!ramfb_fdt_registers(fdt));device_tree(fdt,0);ramfb_be32(fdt+32,0xffffffff);assert(!ramfb_fdt_registers(fdt));device_tree(fdt,0);ramfb_be32(fdt+36,4);assert(!ramfb_fdt_registers(fdt));
 device_tree(fdt,0);struct {Guid guid;void *data;} table={{0xb1b621d5,0xf19c,0x41a5,{0x83,0x0b,0xd9,0x15,0x2c,0x69,0xaa,0xe0}},fdt};System system={.table_count=1,.tables=&table};system_table=&system;assert(ramfb_find_registers()==0x9020000);
 uint8_t smbios[64]={1,8,0,0,1,2,0,0},entry[24]={0};copy(smbios+8,"QEMU\0QEMU Virtual Machine\0",27);
 smbios[35]=127;smbios[36]=4;copy(entry,"_SM3_",5);entry[6]=24;entry[7]=3;ramfb_be64(entry+16,0);
 uint64_t smbios_address=(uintptr_t)smbios;copy(entry+16,&smbios_address,8);uint32_t smbios_size=41;copy(entry+12,&smbios_size,4);
 unsigned sum=0;for(unsigned i=0;i<24;i++)sum+=entry[i];entry[5]=(uint8_t)-sum;
 assert(ramfb_smbios_qemu_virt(entry));smbios[8]='X';assert(!ramfb_smbios_qemu_virt(entry));smbios[8]='Q';entry[5]++;assert(!ramfb_smbios_qemu_virt(entry));entry[5]--;
 table.guid=(Guid){0xf2fd1544,0x9794,0x4a2c,{0x99,0x2e,0xe5,0xbb,0xcf,0x20,0xe3,0x94}};table.data=entry;assert(ramfb_find_registers()==0x9020000);
 expected_pixels=0x123456789abcd000ULL;
 for(failure=0;failure<6;failure++){ramfb_registers=0;submitted=0;int result=ramfb_configure(expected_pixels,1280,800,5120);assert(result==(failure==0));assert(submitted==(failure==0 || failure==5));}
 unsigned before=submitted;assert(!ramfb_configure(0,1280,800,5120));assert(!ramfb_configure(expected_pixels,0,800,5120));assert(!ramfb_configure(expected_pixels,1280,0,5120));assert(!ramfb_configure(expected_pixels,8193,800,32772));assert(!ramfb_configure(expected_pixels,1280,800,5119));assert(!ramfb_configure(expected_pixels,1280,8192,0xffffffff));assert(submitted==before);
 uint32_t boot_context[PF_EFI_CONTEXT_BYTES/4]={0},request[25]={0};context=boot_context;ramfb_active=0;assert(!ramfb_mode(request));
 ramfb_active=1;context[0x13]=0x40000000;context[0x16]=1280;context[0x17]=800;context[0x18]=32;assert(ramfb_mode(request));assert(request[12]==0x40000000 && request[16]==1280 && request[17]==800 && request[18]==32);
 return 0;
}
