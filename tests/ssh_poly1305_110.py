#!/usr/bin/env python3
"""Compare full SSH Poly1305 state updates and tags with native code and arithmetic.

Pooka's Free Software License. Tests cover partial blocks and streamed input.
"""
import argparse,random,struct
from pathlib import Path
from ssh_crypto_110 import loaded,invoke,guard,guarded

def tag(key,message):
    r=int.from_bytes(key[:16],'little')&0x0ffffffc0ffffffc0ffffffc0fffffff
    h=0
    for start in range(0,len(message),16):h=((h+int.from_bytes(message[start:start+16]+b'\1','little'))*r)%((1<<130)-5)
    return ((h+int.from_bytes(key[16:],'little'))&((1<<128)-1)).to_bytes(16,'little')

def context(key):
    words=[int.from_bytes(key[o:o+4],'little')for o in [0,3,6,9,12]]
    r=[words[0]&0x3ffffff,(words[1]>>2)&0x3ffff03,(words[2]>>4)&0x3ffc0ff,(words[3]>>6)&0x3f03fff,(words[4]>>8)&0xfffff]
    return struct.pack('<5I',*r)+bytes(20)+key[16:]+bytes(20)

def exercise(reference,source,output):
    libs=[loaded(reference,source,output,i)for i in [0,1]]
    for i,lib in enumerate(libs):lib.ssh_native=i==0
    rng=random.Random(110)
    for size in [0,1,7,15,16,17,31,32,33,63,64,65,127,255,1024]:
        key=bytes(rng.randrange(256)for _ in range(32));message=bytes(rng.randrange(256)for _ in range(size));expected=tag(key,message)
        for chunk in [max(size,1),1,13,16,31]:
            results=[]
            for lib in libs:
                state=guard(lib,0x3100000,76);lib.cpu.mem_write(state,context(key));data=guard(lib,0x3110000,max(size,1));lib.cpu.mem_write(data,message or b'\0');out=guard(lib,0x3120000,16)
                for start in range(0,size,chunk):invoke(lib,'_ssh_poly1305_update',state,data+start,min(chunk,size-start))
                invoke(lib,'_ssh_poly1305_final',state,out)
                results.append(guarded(lib,out,16));assert guarded(lib,state,76)==bytes(76)
                assert guarded(lib,data,max(size,1))==(message or b'\0')
            assert results==[expected,expected],(size,chunk,[v.hex()for v in results],expected.hex())
        print('Poly1305 native/source and independent tags passed:',size,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.output)
