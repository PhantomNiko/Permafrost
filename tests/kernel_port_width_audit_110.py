#!/usr/bin/env python3
"""Check recovered fixed-width x86 port sites against native IN/OUT instructions.

Pooka's Free Software License. Mixed-width service entries have execution tests.
"""
import argparse,json,re,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from capstone import Cs,CS_ARCH_X86,CS_MODE_32,CS_MODE_64
from native import inspect


def exercise(reference,source,abi,recovery):
 metadata,memory=inspect(reference.read_bytes());names=json.loads(abi.read_text());settings=json.loads(recovery.read_text());text=source.read_text();entries=sorted(int(a,16)for a in names);disassembler=Cs(CS_ARCH_X86,CS_MODE_32 if metadata['cpu']==7 else CS_MODE_64);disassembler.skipdata=True;checked=[]
 replacements=settings['translation']['source_replacements']
 for index,address in enumerate(entries[:-1]):
  key=format(address,'x');edits=replacements.get(key,{})
  if 'in('not in edits and 'out('not in edits:continue
  native=[instruction for instruction in disassembler.disasm(memory[address-metadata['base']:entries[index+1]-metadata['base']],address)if instruction.mnemonic in ['in','out']]
  widths={32 if 'eax'in i.op_str else 16 if re.search(r'\bax\b',i.op_str)else 8 for i in native};assert len(widths)==1 and 8 not in widths,(key,widths)
  match=re.search(r'(?m)^(?:[A-Za-z_][A-Za-z_0-9 *]*[ \t]+)?recovered_'+key+r'\([^;{}]*\)[ \t\r\n]*\{',text);assert match,key
  start=match.end()-1;end=start+1;depth=1
  while depth:
   if text[end]=='{':depth+=1
   elif text[end]=='}':depth-=1
   end+=1
  body=text[start:end];width=widths.pop();calls=re.findall(r'\b(pf_x86_(?:in|out)(?:16|32)|in|out)\(',body)
  assert len(calls)==len(native),(key,len(calls),len(native))
  assert all(call.endswith(str(width))for call in calls),(key,width,calls)
  for operation in ['in','out']:assert sum(i.mnemonic==operation for i in native)==calls.count('pf_x86_'+operation+str(width)),(key,operation)
  checked.append(key)
 assert checked
 print(('IA32'if metadata['cpu']==7 else'x64')+': '+str(len(checked))+' fixed-width timer/clock/UHCI functions retain native port instruction widths and operation counts.')


if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('--source',type=Path,required=True);p.add_argument('--abi',type=Path,required=True);p.add_argument('--recovery',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.abi,a.recovery)
