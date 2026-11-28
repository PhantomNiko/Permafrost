/* Pooka's Free Software License. QEMU boot mouse transport and report guards. */
#include <assert.h>
#include "../recovery/in-progress/firmware/uefi/common/loader.c"
static PFUSB usb;
static void *handles[1]={&usb};
static PFUSBCallback callback;
static unsigned armed,freed,disconnected;
static Status EFI_ABI list(uint32_t kind,Guid *guid,void *key,uintptr_t *count,void ***out){assert(kind==2 && guid==&usb_io_guid && !key);*count=1;*out=handles;return 0;}
static Status EFI_ABI protocol(void *handle,Guid *guid,void **out){assert(handle==&usb && guid==&usb_io_guid);*out=&usb;return 0;}
static Status EFI_ABI release(void *pool){assert(pool==handles);freed++;return 0;}
static Status EFI_ABI disconnect(void *handle,void *driver,void *child){assert(handle==&usb && !driver && !child);disconnected++;return 0;}
static Status EFI_ABI device(PFUSB *self,void *out){assert(self==&usb);clear(out,18);((uint8_t *)out)[8]=0x27;((uint8_t *)out)[9]=6;return 0;}
static Status EFI_ABI interface(PFUSB *self,void *out){assert(self==&usb);uint8_t descriptor[9]={9,4,0,0,1,3,1,2,0};copy(out,descriptor,9);return 0;}
static Status EFI_ABI endpoint(PFUSB *self,uint8_t index,void *out){assert(self==&usb && !index);uint8_t descriptor[7]={7,5,0x81,3,4,0,8};copy(out,descriptor,7);return 0;}
static Status EFI_ABI subscribe(PFUSB *self,uint8_t ep,uint8_t create,uintptr_t interval,uintptr_t bytes,PFUSBCallback cb,void *opaque){assert(self==&usb && ep==0x81 && create==1 && interval==2 && bytes==4 && !opaque && disconnected);callback=cb;armed++;return 0;}
int main(void){
 Services boot={.handles=list,.protocol=protocol,.free_pool=release,.disconnect=disconnect};System table={0};services=&boot;system_table=&table;
 usb=(PFUSB){.async=subscribe,.device=device,.interface=interface,.endpoint=endpoint};
 usb_mouse_devices();assert(usb_mouse_available && armed==1 && freed==1 && disconnected==1);
 uint32_t guarded[10];uint8_t packet[4]={7,128,127,0};
 assert(!callback(packet,2,0,0) && !usb_mouse_read(guarded+1));assert(!callback(packet,4,0,1) && !usb_mouse_read(guarded+1));assert(!callback(0,4,0,0) && !usb_mouse_read(guarded+1));
 for(unsigned x=0;x<256;x++)for(unsigned y=0;y<256;y++){
  guarded[0]=guarded[9]=0xa5a5a5a5;packet[1]=x;packet[2]=y;callback(packet,4,0,0);assert(pointer_read(guarded+1));
  assert(guarded[1]==2 && guarded[2]==7 && !guarded[3] && !guarded[4]);assert(guarded[5]==(uint32_t)(int32_t)(int8_t)x && guarded[6]==(uint32_t)(int32_t)(int8_t)y);assert(!guarded[7] && !guarded[8]);assert(guarded[0]==0xa5a5a5a5 && guarded[9]==0xa5a5a5a5);
 }
 for(unsigned i=0;i<40;i++){packet[1]=i;callback(packet,4,0,0);}for(unsigned i=0;i<31;i++){assert(usb_mouse_read(guarded+1));assert(guarded[5]==i);}assert(!usb_mouse_read(guarded+1));return 0;
}
