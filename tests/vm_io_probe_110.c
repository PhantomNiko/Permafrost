/* Permafrost 1.1 SDK guest integration probe; Pooka's Free Software License.
 * Build with the candidate SDK and launch in a disposable VM. Move/click the
 * pointer, then type a, b, shifted C and Enter. The Home result file records
 * actual input and persistence; the framebuffer also retains the result words.
 * This diagnostic is not installed in release images. */
#include <stdio.h>
#include <stdint.h>
#include <permafrost/native_api.h>

static uintptr_t framebuffer_address(const WmBaremetalProgramFramebufferInfo *info){
 uintptr_t address=info->framebufferPhysical;
#if UINTPTR_MAX > UINT32_MAX
 address|=(uintptr_t)info->framebufferPhysicalHigh<<32;
#endif
 return address;
}
int main(void){
 unsigned keys[16]={0},count=0,motion=0,buttons=0,flags=0,polls=0;
 int last_x=0,last_y=0,delta_x=0,delta_y=0;char text[512];
 unsigned mode=wm_program_enter_graphics_mode();
 WmBaremetalProgramFramebufferInfo info={0};unsigned ready=wm_program_framebuffer_info(&info);
 uintptr_t address=framebuffer_address(&info);
 int drawable=ready && address && info.framebufferBpp==32 && info.framebufferWidth>=256 && info.framebufferHeight>=129 && info.framebufferPitch>=1024;
 if(drawable){
  for(unsigned y=0;y<128;y++){
   volatile uint32_t *row=(volatile uint32_t *)(address+(uintptr_t)y*info.framebufferPitch);
   for(unsigned x=0;x<256;x++)row[x]=(x<<info.redShift)|((y*255/127)<<info.greenShift)|((x^y)<<info.blueShift);
  }
  wm_program_present_framebuffer(0,0,256,128);
 }
 int length=snprintf(text,sizeof text,"mode=%u fb=%u width=%u height=%u bpp=%u",mode,ready,info.framebufferWidth,info.framebufferHeight,info.framebufferBpp);
 wm_program_write_file("\\Home\\PFVmIOReady.txt",text,length);
 for(;;){
  unsigned key=wm_program_poll_key_ax();WmBaremetalProgramPointerInfo pointer={0};
  if(wm_program_pointer_state(&pointer)){
   polls++;flags|=pointer.flags;
   if(pointer.dx || pointer.dy || pointer.x!=last_x || pointer.y!=last_y)motion++;
   delta_x+=pointer.dx;delta_y+=pointer.dy;
   last_x=pointer.x;last_y=pointer.y;buttons|=pointer.buttons;
  }
  if(key && count<16){keys[count++]=key;if((key&255)==13 || count==16)break;}
  wm_program_wait_microseconds(1000);
 }
 length=snprintf(text,sizeof text,"count=%u motion=%u buttons=%x flags=%x polls=%u dx=%d dy=%d keys=",count,motion,buttons,flags,polls,delta_x,delta_y);
 for(unsigned i=0;i<count && length<470;i++)length+=snprintf(text+length,sizeof(text)-length,"%x,",keys[i]);
 wm_program_write_file("\\Home\\PFVmIOResult.txt",text,length);
 if(drawable){
  volatile uint32_t *row=(volatile uint32_t *)(address+128*info.framebufferPitch);
  row[0]=count;row[1]=motion;row[2]=buttons;
  for(unsigned i=0;i<count;i++)row[3+i]=keys[i];
  wm_program_present_framebuffer(0,128,32,1);
 }
 for(;;)wm_program_wait_microseconds(10000);
}
