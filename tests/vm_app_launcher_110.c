/* Source-image application integration fixture; Pooka's Free Software License. */
#include <permafrost/native_api.h>
#include <stdint.h>
#include <stdio.h>

#ifndef PF_VM_APP_PATH
#define PF_VM_APP_PATH "\\Applications\\3D Demo.app"
#endif

int main(void)
{
    const uint32_t mode=WM_BAREMETAL_PROGRAM_LAUNCH_DEFAULT |
                        WM_BAREMETAL_PROGRAM_LAUNCH_NONBLOCKING;
    wm_program_write_file("\\Home\\PFAppStart.txt","started",7);
    uint32_t desktop=wm_program_launch_file("\\Applications\\Tundra.app",mode);
    for(unsigned i=0;i<100;++i) {
        wm_program_thread_yield();
        wm_program_wait_microseconds(100000);
    }
    uint32_t application=wm_program_launch_file(PF_VM_APP_PATH,mode);
    char result[128];
    int length=snprintf(result,sizeof result,"desktop=%u application=%u",desktop,application);
    wm_program_write_file("\\Home\\PFAppLaunch.txt",result,(uint32_t)length);
    for(;;) {
        wm_program_thread_yield();
        wm_program_wait_microseconds(100000);
    }
}
