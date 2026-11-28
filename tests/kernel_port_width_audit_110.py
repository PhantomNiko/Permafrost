#!/usr/bin/env python3
"""Check recovered x86 port sites against native IN/OUT instruction widths.

Pooka's Free Software License. Mixed-width interrupt PCI entries also have execution tests.
"""
import argparse,json,re,sys
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from capstone import Cs,CS_ARCH_X86,CS_MODE_32,CS_MODE_64
from native import inspect


def exercise(reference,source,abi,recovery):
 metadata,memory=inspect(reference.read_bytes());names=json.loads(abi.read_text());settings=json.loads(recovery.read_text());text=source.read_text();entries=sorted(int(a,16)for a in names);disassembler=Cs(CS_ARCH_X86,CS_MODE_32 if metadata['cpu']==7 else CS_MODE_64);disassembler.skipdata=True;checked=[]
 replacements=settings['translation']['source_replacements']
 for index,address in enumerate(entries[:-1]):
  key=format(address,'x');edits=replacements.get(key,{})
  if not any(re.search(r'\b(?:in|out)\(',key)for key in edits):continue
  native=[instruction for instruction in disassembler.disasm(memory[address-metadata['base']:entries[index+1]-metadata['base']],address)if instruction.mnemonic in ['in','out']]
  expected=Counter((i.mnemonic,32 if 'eax'in i.op_str else 16 if re.search(r'\bax\b',i.op_str)else 8)for i in native)
  match=re.search(r'(?m)^(?:[A-Za-z_][A-Za-z_0-9 *]*[ \t]+)?recovered_'+key+r'\([^;{}]*\)[ \t\r\n]*\{',text);assert match,key
  start=match.end()-1;end=start+1;depth=1
  while depth:
   if text[end]=='{':depth+=1
   elif text[end]=='}':depth-=1
   end+=1
  calls=re.findall(r'\b(pf_x86_(?:in|out)(?:16|32)|in|out)\(',text[start:end])
  actual=Counter((re.search(r'(in|out)',call).group(1),int(call[-2:])if call.startswith('pf_x86_')else 8)for call in calls)
  assert expected==actual,(key,expected,actual)
  checked.append(key)
 assert checked
 print(('IA32'if metadata['cpu']==7 else'x64')+': '+str(len(checked))+' timer/clock/UHCI/interrupt PCI functions retain native port instruction widths and operation counts.')


if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('--source',type=Path,required=True);p.add_argument('--abi',type=Path,required=True);p.add_argument('--recovery',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.abi,a.recovery)
