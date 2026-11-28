#!/usr/bin/env python3
"""Compare both result words of ARM32 unsigned floating conversions.
Pooka's Free Software License. Executes the native conversion loops intact.
"""
import argparse,random
from pathlib import Path
from dll import DLL
from native import inspect


def exercise(reference,source):
    rng=random.Random(110)
    cases=[0,1,2,3,0xffffffff,0x100000000,0x7fffffffffffffff,0xffffffffffffffff]
    cases += [(1<<bit)+delta for bit in range(1,64)for delta in[-1,0,1]]
    cases += [rng.getrandbits(64)for _ in range(256)]
    results=[]
    for native,path in [(True,reference),(False,source)]:
        lib=DLL(path,api_base=0x40010800,poison_stack=True)
        meta,_=inspect(path.read_bytes());symbols={name:lib.base+value-meta['base']for value,name in meta['symbols']}
        lib.exports['double']=lib.base+0x5c88 if native else symbols['___floatundidf']
        lib.exports['float']=lib.base+0x247c if native else symbols['___floatundisf']
        rows=[]
        for value in cases:
            low,high=value&0xffffffff,value>>32
            rows.append((lib.call('double',low,high,result_bits=64),lib.call('float',low,high,result_bits=32)))
        results.append(rows)
    assert results[0]==results[1],[(hex(v),n,c)for v,n,c in zip(cases,*results)if n!=c][:10]
    print('ARM32 unsigned conversion:',len(cases)*2,'native/C full-word double and float results match.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);a=p.parse_args();exercise(a.reference,a.source)
