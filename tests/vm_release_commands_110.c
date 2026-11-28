/* Pooka's Free Software License. Booted source/runtime integration fixture. */
#include <permafrost/native_api.h>
#include <stdio.h>
#include <string.h>

static char output[32768];
static WmBaremetalProgramProcessInfo processes[32];
static void wait_command(const char *name)
{
    for(;;) {
        wm_program_thread_yield();wm_program_wait_microseconds(1000);
        uint32_t count=0;unsigned active=0;
        if(!wm_program_process_list(processes,32,&count))return;
        if(count>32)count=32;
        for(uint32_t i=0;i<count;++i) {
            if(strstr(processes[i].executablePath,name) && processes[i].threadCount &&
               !(processes[i].flags&WM_BAREMETAL_PROGRAM_PROCESS_FLAG_FAULTED))active=1;
        }
        if(!active)return;
    }
}
static void wait_file(const char *path,uint32_t size)
{
    WmBaremetalProgramFileInfo info;
    for(;;) {
        memset(&info,0,sizeof info);
        if(wm_program_stat_file(path,&info) && info.size>=size)return;
        wm_program_thread_yield();wm_program_wait_microseconds(1000);
    }
}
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
    unsigned directory=wm_program_create_directory("\\Home\\PFDirectory");
    char directory_error[256]={0};wm_program_last_error(directory_error,sizeof directory_error);
    wm_program_write_file("\\Home\\PFDirectoryError.txt",directory_error,(uint32_t)strlen(directory_error));
    char directory_result[64];int directory_length=snprintf(directory_result,sizeof directory_result,"mkdir=%u",directory);
    wm_program_write_file("\\Home\\PFDirectoryResult.txt",directory_result,(uint32_t)directory_length);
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
    const char *names[]={"\\Binary\\lua","\\Binary\\rwby","\\Binary\\winterscript",
                         "\\Binary\\PFZ1","\\Binary\\PFZ1","\\Home\\SDK-C","\\Home\\SDK-CPP"
#ifdef PF_VM_ERROR_CASES
                         ,"\\Binary\\lua","\\Binary\\rwby","\\Binary\\winterscript"
#endif
    };
    for(unsigned i=0;i<sizeof commands/sizeof commands[0];++i) {
        run(i,commands[i]);
        wait_command(names[i]);
        if(i==3)wait_file("\\Home\\PFRuntime.picozip",16);
        if(i==4) {
            wait_file("\\Home\\PFExtract\\PFRuntime.lua",(uint32_t)strlen(script));
            WmBaremetalProgramFileInfo info={0};
            if(wm_program_read_file_on_device(wm_program_current_device_id(),"\\Home\\PFExtract\\PFRuntime.lua",&info)) {
                const char *data=(const char *)(uintptr_t)info.dataPhysical;
                if(info.size==strlen(script) && !memcmp(data,script,info.size))
                    wm_program_write_file("\\Home\\PFArchiveVerified.txt","verified",8);
            }
        }
        uint32_t process_count=0;wm_program_process_list(processes,32,&process_count);
        char records[96];snprintf(records,sizeof records,"\\Home\\PFProcesses%u.bin",i);
        wm_program_write_file(records,processes,sizeof processes);
        char finished[96];snprintf(finished,sizeof finished,"\\Home\\PFCommand%uFinished.txt",i);
        wm_program_write_file(finished,"finished",8);
    }
    wm_program_write_file("\\Home\\PFCommandsDone.txt","done",4);
    for(;;){wm_program_thread_yield();wm_program_wait_microseconds(100000);}
}
