/* Firmware-owned QEMU boot mouse transport; Pooka's Free Software License.
 * USB boot mouse reports carry buttons followed by signed relative bytes. */
static volatile unsigned usb_mouse_head,usb_mouse_tail;
static uint8_t usb_mouse_packets[32][3];
static unsigned usb_mouse_available;
static Status EFI_ABI usb_mouse_report(void *data,uintptr_t length,void *opaque,uint32_t result){
 (void)opaque;if(result || !data || length<3)return 0;
 unsigned head=usb_mouse_head,next=(head+1)&31;
 if(next==usb_mouse_tail)return 0;
 copy(usb_mouse_packets[head],data,3);__asm__ volatile("":::"memory");usb_mouse_head=next;return 0;
}
static void usb_mouse_devices(void){
 uintptr_t count=0;void **handles=0;
 if(failed(services->handles(2,&usb_io_guid,0,&count,&handles)))return;
 for(uintptr_t i=0;i<count && i<4096 && !usb_mouse_available;i++){
  PFUSB *usb=0;uint8_t device[18]={0},interface[9]={0},endpoint[7]={0};
  if(failed(services->protocol(handles[i],&usb_io_guid,(void **)&usb)) || !usb || !usb->device || !usb->interface || !usb->endpoint || !usb->async)continue;
  if(usb->device(usb,device) || usb->interface(usb,interface))continue;
  if(device[8]!=0x27 || device[9]!=6 || interface[5]!=3 || interface[6]!=1 || interface[7]!=2)continue;
  for(unsigned e=0;e<interface[4] && e<16;e++){
   if(usb->endpoint(usb,(uint8_t)e,endpoint) || !(endpoint[2]&0x80) || (endpoint[3]&3)!=3)continue;
   unsigned bytes=endpoint[4]|(unsigned)endpoint[5]<<8;
   if(bytes<3 || bytes>64)continue;
   /* Release a firmware mouse driver's subscription before taking its endpoint. */
   if(!services->disconnect || failed(((Status(EFI_ABI *)(void *,void *,void *))services->disconnect)(handles[i],0,0)))continue;
   if(!usb->async(usb,endpoint[2],1,2,bytes,usb_mouse_report,0)){
    usb_mouse_available=1;message("Firmware USB mouse ready.\r\n");break;
   }
  }
 }
 services->free_pool(handles);
}
static unsigned usb_mouse_read(uint32_t *out){
 unsigned tail=usb_mouse_tail;if(tail==usb_mouse_head)return 0;
 uint8_t packet[3];copy(packet,usb_mouse_packets[tail],3);usb_mouse_tail=(tail+1)&31;
 clear(out,32);out[0]=2;out[1]=packet[0]&7;
 out[4]=(uint32_t)(int32_t)(int8_t)packet[1];out[5]=(uint32_t)(int32_t)(int8_t)packet[2];return 1;
}
