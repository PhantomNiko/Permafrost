#!/usr/bin/env python3
"""Compare SSH configuration service arguments, typed values and startup output.

Pooka's Free Software License. Both complete command entries execute; only
kernel services supply configuration, network presence and Escape input.
"""
import argparse
from pathlib import Path
from ssh_command_110 import execute

def exercise(reference,source,output):
    base=dict(port=2222,username='fixture',password='secret',dhcp=False,
              address='10.0.2.15',netmask='255.255.255.0',gateway='10.0.2.2',
              banner='Permafrost fixture',hostname='fixture',host_key='',
              max_sessions=2,verbose=True)
    for changes in [{},{'port':2222.0,'max_sessions':3.0},
                    {'dhcp':True,'verbose':False,'username':'*','password':'*'},
                    {'port':2222.75,'max_sessions':0,'verbose':'true','dhcp':'0'},
                    {'port':70000,'max_sessions':8,'username':'','address':'invalid'},
                    {'port':True,'max_sessions':True,'verbose':False},
                    {'host_key':'000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f'}]:
        config={**base,**changes}
        results=[execute(reference,source,output,which,2,config)for which in [0,1]]
        assert results[0]==results[1],(changes,results)
        queried=[event[1]for event in results[0][0][1]if event[0]=='configuration']
        assert set(config)<=set(queried),(changes,queried)
        print('SSH native/source typed configuration passed:',changes,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.output)
