/* Pooka's Free Software License. Booted source/runtime integration fixture. */
#include <permafrost/native_api.h>
#include <stdio.h>
#include <string.h>

static char output[32768];
static void run(unsigned index,const char *command)
{
    char path[96],result[96];
    snprintf(path,sizeof path,"\\Home\\PFCommand%02u.txt",index);
    wm_program_write_file("\\Home\\PFCommandCurrent.txt",command,(uint32_t)strlen(command));
    memset(output,0,sizeof output);
    uint32_t status=wm_program_execute_command_line(command,output,sizeof output);
    int length=snprintf(result,sizeof result,"status=%u\n",status);
    wm_program_write_file(path,result,(uint32_t)length);
    snprintf(path,sizeof path,"\\Home\\PFCommand%02uOutput.txt",index);
    wm_program_write_file(path,output,(uint32_t)strlen(output));
}
int main(void)
{
    const char *script="answer=6*7\nprint(answer)\nprint(2.5)\nprint(\"permafrost\")\n";
    const char *files[]={"\\Home\\PFRuntime.lua","\\Home\\PFRuntime.rb","\\Home\\PFRuntime.ws"};
    for(unsigned i=0;i<3;++i)wm_program_write_file(files[i],script,(uint32_t)strlen(script));
    const char *commands[]={
        "\\Binary\\lua {Script=\"\\Home\\PFRuntime.lua\",Monitor=false}",
        "\\Binary\\rwby {Script=\"\\Home\\PFRuntime.rb\",Monitor=false}",
        "\\Binary\\winterscript {Script=\"\\Home\\PFRuntime.ws\",Monitor=false}",
        "\\Binary\\PFZ1 {Input=\"\\Home\\PFRuntime.lua\",Output=\"\\Home\\PFRuntime.picozip\",Operation=\"Compress\"}",
        "\\Binary\\PFZ1 {Input=\"\\Home\\PFRuntime.picozip\",Output=\"\\Home\\PFExtract\",Operation=\"Extract\"}",
        "\\Home\\SDK-C",
        "\\Home\\SDK-CPP"
#ifdef PF_VM_ERROR_CASES
        ,"\\Binary\\lua {Script=\"\\Home\\absent.lua\",Monitor=false}",
        "\\Binary\\rwby {Script=\"\\Home\\absent.rb\",Monitor=false}",
        "\\Binary\\winterscript {Script=\"\\Home\\absent.ws\",Monitor=false}"
#endif
    };
    for(unsigned i=0;i<sizeof commands/sizeof commands[0];++i) {
        run(i,commands[i]);
        for(unsigned j=0;j<3;++j) {
            wm_program_thread_yield();wm_program_wait_microseconds(10000);
        }
    }
    wm_program_write_file("\\Home\\PFCommandsDone.txt","done",4);
    for(;;){wm_program_thread_yield();wm_program_wait_microseconds(100000);}
}
