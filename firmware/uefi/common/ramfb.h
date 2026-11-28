/* QEMU RAM framebuffer mode setting from the recovered fw_cfg DMA contract.
 * Pooka's Free Software License. Device discovery uses firmware FDT/SMBIOS.
 * Wire layout: https://www.qemu.org/docs/master/specs/fw_cfg.html */
static uintptr_t ramfb_registers;
static unsigned ramfb_active;
static uint32_t *ramfb_pixels;
static size_t ramfb_capacity;
static void ramfb_be32(uint8_t *out,uint32_t value){for(unsigned i=0;i<4;i++)out[i]=(uint8_t)(value>>(24-8*i));}
static void ramfb_be64(uint8_t *out,uint64_t value){ramfb_be32(out,(uint32_t)(value>>32));ramfb_be32(out+4,(uint32_t)value);}
static uintptr_t ramfb_fdt_registers(const uint8_t *fdt){
 if(!fdt || be32(fdt)!=0xd00dfeedU)return 0;
 uint32_t total=be32(fdt+4),structure=be32(fdt+8),strings=be32(fdt+12),string_bytes=be32(fdt+32),structure_bytes=be32(fdt+36);
 if(total<40 || total>0x1000000U || structure>total || structure_bytes>total-structure || strings>total || string_bytes>total-strings)return 0;
 const uint8_t *p=fdt+structure,*end=p+structure_bytes;unsigned depth=0;uintptr_t addresses[64]={0};uint8_t matches[64]={0};
 while(p+4<=end){
  uint32_t token=be32(p);p+=4;
  if(token==1){
   if(depth>=63)return 0;depth++;addresses[depth]=0;matches[depth]=0;while(p<end && *p)p++;if(p==end)return 0;p++;p=fdt+(((uintptr_t)(p-fdt)+3)&~(uintptr_t)3);
  }else if(token==2){
   if(!depth)return 0;if(matches[depth] && addresses[depth])return addresses[depth];depth--;
  }else if(token==3){
   if(p+8>end)return 0;uint32_t bytes=be32(p),name=be32(p+4);p+=8;
   if(bytes>(size_t)(end-p) || name>=string_bytes)return 0;
   const uint8_t *text=fdt+strings+name;size_t available=string_bytes-name;
   if(available>=11 && equal(text,"compatible",11)){
    const uint8_t *q=p,*limit=p+bytes;
    while(q<limit){const uint8_t *start=q;while(q<limit && *q)q++;if(q==limit)break;
     if(q-start==16 && equal(start,"qemu,fw-cfg-mmio",16)){matches[depth]=1;break;}q++;
    }
   }else if(available>=4 && equal(text,"reg",4) && depth){
    uint64_t value=bytes>=16?((uint64_t)be32(p)<<32|be32(p+4)):bytes>=8?be32(p):0;
    if(value && value<=UINTPTR_MAX && !(value&7))addresses[depth]=(uintptr_t)value;
   }
   p+=bytes;p=fdt+(((uintptr_t)(p-fdt)+3)&~(uintptr_t)3);
  }else if(token==4)continue;else if(token==9)break;else return 0;
 }
 return 0;
}
static int ramfb_smbios_qemu_virt(const uint8_t *entry){
 if(!entry || !equal(entry,"_SM3_",5) || entry[6]<24 || entry[6]>32)return 0;
 unsigned checksum=0;for(unsigned i=0;i<entry[6];i++)checksum+=entry[i];if(checksum&255)return 0;
 uint32_t size=le32(entry+12);uint64_t address=le64(entry+16);
 if(size<8 || size>0x1000000U || address<4096 || address>UINTPTR_MAX || size>UINTPTR_MAX-(uintptr_t)address)return 0;
 const uint8_t *record=(const uint8_t *)(uintptr_t)address,*end=record+size;
 while(record+4<=end){
  unsigned type=record[0],length=record[1];if(length<4 || (size_t)(end-record)<length+2)return 0;
  const uint8_t *strings=record+length,*next=strings;
  while(next+1<end && (next[0] || next[1]))next++;if(next+1>=end)return 0;
  if(type==1 && length>=8){
   const uint8_t *manufacturer=0,*product=0,*p=strings;unsigned index=1;
   while(p<next){if(index==record[4])manufacturer=p;if(index==record[5])product=p;while(p<=next && *p)p++;p++;index++;}
   if(manufacturer && product && (size_t)(next-manufacturer)>=4 && (size_t)(next-product)>=20 &&
      equal(manufacturer,"QEMU",5) && equal(product,"QEMU Virtual Machine",21))return 1;
  }
  if(type==127)return 0;record=next+2;
 }
 return 0;
}
static uintptr_t ramfb_find_registers(void){
 static const Guid fdt_guid={0xb1b621d5,0xf19c,0x41a5,{0x83,0x0b,0xd9,0x15,0x2c,0x69,0xaa,0xe0}};
 static const Guid smbios3_guid={0xf2fd1544,0x9794,0x4a2c,{0x99,0x2e,0xe5,0xbb,0xcf,0x20,0xe3,0x94}};
 struct Configuration {Guid guid;void *data;};
 if(!system_table || !system_table->tables || system_table->table_count>4096)return 0;
 const struct Configuration *table=system_table->tables;
 for(uintptr_t i=0;i<system_table->table_count;i++)if(equal(&table[i].guid,&fdt_guid,sizeof(Guid))){uintptr_t address=ramfb_fdt_registers(table[i].data);if(address)return address;}
 /* QEMU virt firmware may publish ACPI instead of a device tree. Its exact
  * SMBIOS machine identity selects the recovered virt fw_cfg register base. */
 for(uintptr_t i=0;i<system_table->table_count;i++)if(equal(&table[i].guid,&smbios3_guid,sizeof(Guid)) && ramfb_smbios_qemu_virt(table[i].data))return 0x9020000U;
 return 0;
}
#ifndef PF_RAMFB_SELECT
#define PF_RAMFB_SELECT ramfb_select
static void ramfb_select(uint16_t selector){
 *(volatile uint16_t *)(ramfb_registers+8)=(uint16_t)((selector>>8)|(selector<<8));
}
#endif
#ifndef PF_RAMFB_READ
#define PF_RAMFB_READ ramfb_read
static void ramfb_read(uint8_t *out,size_t bytes){while(bytes--)*out++=*(volatile uint8_t *)ramfb_registers;}
#endif
#ifndef PF_RAMFB_SUBMIT
#define PF_RAMFB_SUBMIT ramfb_submit
static int ramfb_submit(volatile uint8_t *transfer){
 uint8_t address[8];ramfb_be64(address,(uintptr_t)transfer);uint64_t encoded;copy(&encoded,address,8);
 __sync_synchronize();*(volatile uint64_t *)(ramfb_registers+16)=encoded;
 for(unsigned attempt=0;attempt<1000000;attempt++){
  __sync_synchronize();uint32_t control=(uint32_t)transfer[0]<<24|(uint32_t)transfer[1]<<16|(uint32_t)transfer[2]<<8|transfer[3];
  if(!control)return 1;if(control&1)return 0;
 }
 return 0;
}

#endif
static int ramfb_configure(uint64_t pixels,uint32_t width,uint32_t height,uint32_t pitch){
 if(!pixels || !width || !height || width>8192 || height>8192 || pitch<width*4 || (uint64_t)pitch*height>0x4000000U)return 0;
 if(!ramfb_registers)ramfb_registers=ramfb_find_registers();if(!ramfb_registers)return 0;
 uint8_t info[4];PF_RAMFB_SELECT(0);PF_RAMFB_READ(info,4);if(!equal(info,"QEMU",4))return 0;
 PF_RAMFB_SELECT(1);PF_RAMFB_READ(info,4);if(!(le32(info)&2))return 0;
 PF_RAMFB_SELECT(0x19);PF_RAMFB_READ(info,4);uint32_t entries=be32(info);if(entries>4096)return 0;
 uint16_t selector=0;
 for(uint32_t i=0;i<entries;i++){
  uint8_t entry[64];PF_RAMFB_READ(entry,sizeof entry);
  if(equal(entry+8,"etc/ramfb",10)){selector=(uint16_t)((uint16_t)entry[4]<<8|entry[5]);break;}
 }
 if(!selector)return 0;
 uint8_t config[28] __attribute__((aligned(16)))={0};
 ramfb_be64(config,pixels);ramfb_be32(config+8,0x34325258U);ramfb_be32(config+16,width);ramfb_be32(config+20,height);ramfb_be32(config+24,pitch);
 volatile uint8_t transfer[16] __attribute__((aligned(16)))={0};
 ramfb_be32((uint8_t *)transfer,((uint32_t)selector<<16)|0x18U);ramfb_be32((uint8_t *)transfer+4,sizeof config);ramfb_be64((uint8_t *)transfer+8,(uintptr_t)config);
 return PF_RAMFB_SUBMIT(transfer);
}
