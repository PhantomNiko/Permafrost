#!/usr/bin/env python3
"""Compare SSH packet framing and ChaCha sealing through complete native entries.

Pooka's Free Software License. Only padding entropy is a deterministic oracle.
"""
import argparse,struct
from pathlib import Path
from ssh_crypto_110 import loaded,invoke,guard,guarded
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import UC_X86_REG_RDI,UC_X86_REG_RSI,UC_X86_REG_RSP

def exercise(reference,source,output):
    libs=[loaded(reference,source,output,i)for i in [0,1]]
    for i,lib in enumerate(libs):
        lib.ssh_native=i==0;assert lib.cpu_type==0x1000007
        def entropy(cpu,a,n,u,lib=lib):
            pointer=cpu.reg_read(UC_X86_REG_RDI);count=cpu.reg_read(UC_X86_REG_RSI)
            assert count<256;cpu.mem_write(pointer,bytes((j*17+3)&255 for j in range(count)))
            sp=cpu.reg_read(UC_X86_REG_RSP);pc=int.from_bytes(cpu.mem_read(sp,8),'little');cpu.reg_write(UC_X86_REG_RSP,sp+8);cpu.reg_write(lib.pc,pc)
        lib.poly_states=[]
        def poly_state(cpu,a,n,u,lib=lib):
            pointer=cpu.reg_read(UC_X86_REG_RDI);lib.poly_states.append(bytes(cpu.mem_read(pointer,76)))
        at=lib.exports['_ssh_poly1305_final'];lib.cpu.hook_add(UC_HOOK_CODE,poly_state,begin=at,end=at)
        at=lib.exports['_ssh_random_bytes'];lib.cpu.hook_add(UC_HOOK_CODE,entropy,begin=at,end=at)
    for cipher in [0,1]:
        for size in [0,1,2,7,8,15,16,17,31,64,255,1024]:
            for seq in [0,1,255,0x12345678]:
                payload=bytes([2])+bytes(max(size-1,0)) if size else b'';results=[]
                for lib in libs:
                    session=guard(lib,0x3100000,0x900);connection=guard(lib,0x3110000,0x100);data=guard(lib,0x3120000,max(size,1));workspace=guard(lib,0x3130000,0x9000);ring=guard(lib,0x3150000,0x8000)
                    lib.cpu.mem_write(session,bytes(0x900));lib.cpu.mem_write(connection,bytes(0x100));lib.cpu.mem_write(data,payload or b'\0')
                    for offset,raw in [(8,struct.pack('<Q',connection)),(0x10,struct.pack('<I',7)),(0x148,struct.pack('<Q',workspace)),(0x15c,struct.pack('<I',seq)),(0x2fc,struct.pack('<I',cipher)),(0x305,bytes(range(64)))]:lib.cpu.mem_write(session+offset,raw)
                    lib.cpu.mem_write(connection,struct.pack('<II',2,7));lib.cpu.mem_write(connection+0x40,struct.pack('<Q',ring))
                    ok=invoke(lib,'_ssh_session_send_packet',session,data,size,result_bits=8);assert ok==1,(cipher,size,seq)
                    length=int.from_bytes(lib.cpu.mem_read(connection+0x4c,4),'little');assert length<0x9000
                    results.append(bytes(lib.cpu.mem_read(ring,length)))
                    guarded(lib,session,0x900);guarded(lib,connection,0x100);guarded(lib,workspace,0x9000);guarded(lib,ring,0x8000)
                assert results[0]==results[1],(cipher,size,seq,[r.hex()for r in results])
                if cipher==1 and size>=7:
                    # A valid IGNORE payload exercises authentication and decryption
                    # without requiring an already negotiated application channel.
                    received=[]
                    for lib in libs:
                        session=guard(lib,0x3100000,0xe00);connection=guard(lib,0x3110000,0x100);wire=guard(lib,0x3120000,len(results[0]));workspace=guard(lib,0x3130000,0x9000);ring=guard(lib,0x3150000,0x8000)
                        lib.cpu.mem_write(session,bytes(0xe00));lib.cpu.mem_write(connection,bytes(0x100));lib.cpu.mem_write(wire,results[0])
                        for offset,raw in [(8,struct.pack('<Q',connection)),(0x10,struct.pack('<I',7)),(0x138,struct.pack('<Q',wire)),(0x140,struct.pack('<I',len(results[0]))),(0x148,struct.pack('<Q',workspace)),(0x150,struct.pack('<Q',workspace+0x4000)),(0x158,struct.pack('<I',seq)),(0x160,struct.pack('<I',1)),(0x169,bytes(range(64))),(0x2f4,struct.pack('<I',16))]:lib.cpu.mem_write(session+offset,raw)
                        lib.cpu.mem_write(connection,struct.pack('<II',2,7));lib.cpu.mem_write(connection+0x40,struct.pack('<Q',ring))
                        try:invoke(lib,'_ssh_session_process_packets',session)
                        except Exception:
                            from unicorn.x86_const import UC_X86_REG_RDX
                            print('Poly states',[[x.hex()for x in l.poly_states[-2:]]for l in libs],flush=True);print('Receive failure',lib.ssh_native,size,seq,[hex(lib.cpu.reg_read(r))for r in [UC_X86_REG_RDI,UC_X86_REG_RSI,UC_X86_REG_RDX]],flush=True);raise
                        remaining=int.from_bytes(lib.cpu.mem_read(session+0x140,4),'little');closed=lib.cpu.mem_read(session+0xdec,1)[0]
                        received.append((remaining,closed,bytes(lib.cpu.mem_read(workspace,32))))
                    assert received[0][:2]==(0,0),(cipher,size,seq,'native rejected packet',received)
                    assert received[0]==received[1],(cipher,size,seq,'packet receive differs',received)

            print('SSH native/source packet sealing passed:',cipher,size,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.output)
