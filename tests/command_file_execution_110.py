#!/usr/bin/env python3
"""Execute language command files with real native/source runtime libraries.

Pooka's Free Software License. Kernel files and console are bounded oracles;
command entry, import ABI, file streams, compilation and evaluation execute.
"""
import argparse,struct
from pathlib import Path
from lua_command_fixture_110 import run_command
from unicorn import UC_HOOK_CODE


class Files:
    def __init__(self,code):
        self.files={'\\Home\\fixture':code};self.next=0x3400000
    def setup(self,lib,args,text,events):
        cpu=lib.cpu;lib.instruction_limit=100000000
        def current(c,a,n,u):c.reg_write(lib.result,0)
        def filesystem(c,a,n,u):
            device,out=args(2);c.mem_write(out,bytes(8)+struct.pack('<I',1)+bytes(128));c.reg_write(lib.result,1)
        def info(c,a,n,on_device):
            if on_device:device,path,out=args(3)
            else:path,out=args(2)
            name=text(path).decode();data=self.files.get(name);events.append(('file-info',name))
            if data is not None:
                pointer=self.next;self.next+=(len(data)+4095)&-4096;self.next+=4096
                c.mem_write(pointer,data+b'\0');c.mem_write(out,struct.pack('<3I',pointer,len(data),0))
            c.reg_write(lib.result,int(data is not None))
        def write(c,a,n,on_device):
            if on_device:device,path,pointer,size=args(4)
            else:path,pointer,size=args(3)
            assert size<0x1000000
            name=text(path).decode();self.files[name]=bytes(c.mem_read(pointer,size));events.append(('file-write',name,size));c.reg_write(lib.result,1)
        opcode=b'\xc3'if lib.cpu_type in(7,0x1000007)else struct.pack('<I',0xe12fff1e if lib.cpu_type==12 else 0xd65f03c0)
        services=[(0xbc,current,None),(0x110,filesystem,None),(0x34,info,False),
                  (0xc8,info,True),(0x218,info,True),(0x21c,info,True),
                  (0x38,write,False),(0xd0,write,True)]
        for table in lib.api_tables:cpu.mem_write(table+8,struct.pack('<I',0x260))
        for i,(slot,callback,context)in enumerate(services):
            target=0x24000+i*0x100;cpu.mem_write(target,opcode)
            cpu.hook_add(UC_HOOK_CODE,callback,context,begin=target,end=target)
            for table in lib.api_tables:cpu.mem_write(table+slot,struct.pack('<I',target))


def exercise(command,reference,source,native_library,library,output):
    cases=[b'answer=6*7\nprint(answer)\n',b'print(2.5)\nprint("permafrost")\n',
           b'answer=6*7\nprint(answer)\nprint(2.5)\nprint("permafrost")\n']
    for code in cases:
        results=[]
        for which,provider in enumerate([native_library,library]):
            print(command,"native"if which==0 else"C",code,flush=True)
            fs=Files(code)
            status,events=run_command(reference,source,provider,which,output,
                ['Script=\\Home\\fixture','Monitor=false'],command=command,kernel_setup=fs.setup)
            lines=[event[1]for event in events if event[0]=='line']
            results.append((status,lines,fs.files))
        assert results[0]==results[1],(command,code,results)
        expected=([b'42']if b'answer' in code else[])+([b'2.500000',b'permafrost']if b'2.5'in code else[])
        # Standalone WinterScript also prints the file's final scalar result.
        assert results[0][1][:len(expected)]==expected,(code,results)
        print(command,'native/source file execution passed:',code,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['lua','rwby','winterscript']);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--native-library',type=Path,required=True);p.add_argument('--library',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();exercise(a.command,a.reference,a.source,a.native_library,a.library,a.output)
