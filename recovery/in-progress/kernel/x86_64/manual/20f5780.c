/* Pooka's Free Software License. Native scheduler idle/wake contract. */
#include "functions.h"
/* HLT resumes after an interrupt; it does not terminate the idle routine.
 * Preserve the caller's interrupt mask and restart idle time accounting. */
void recovered_20f5780(char *cpu){
 if(!cpu || *(uint64_t *)(cpu+0x20) || !cpu[0xb0])return;
 recovered_200d150();
 if(cpu[0]==1){
  uint64_t now=0;
  uint8_t ready=(uint8_t)recovered_20253e0((long *)&now);
  uint32_t ticks=cpu[1]?0:recovered_2010490();
  if(cpu[0]==1){
   cpu[0]=0;
   uint64_t elapsed;
   if(cpu[1]==1){
    uint64_t previous=*(uint64_t *)(cpu+8);
    if(!ready || now<previous)goto pf_idle_wait;
    elapsed=now-previous;
   }else elapsed=(uint64_t)(uint32_t)(ticks-*(uint32_t *)(cpu+0x10))*0xd6a1U;
   if(elapsed>UINT32_MAX)elapsed=UINT32_MAX;
   uint64_t total=elapsed+*(uint32_t *)(cpu+0x14);
   uint64_t quotient=(uint64_t)(((uint128)total*0x131587ba2fbd0ULL)>>64);
   *(uint32_t *)(cpu+0x14)=(uint32_t)(total-quotient*0xd6a1U);
   if(total>0xd6a0U)__atomic_fetch_add((uint32_t *)(cpu+0x18),(uint32_t)(total/0xd6a1U),__ATOMIC_SEQ_CST);
  }
 }
pf_idle_wait:;
 uintptr_t saved_flags;
 __asm__ volatile("pushfq; popq %0; cli; sti; hlt; cli":"=r"(saved_flags)::"memory","cc");
 if(saved_flags&0x200U)pf_write_in_IF(1);
 if(cpu[0]==0){
  uint64_t now=0;
  uint8_t ready=(uint8_t)recovered_20253e0((long *)&now);
  uint32_t ticks=ready?0:recovered_2010490();
  cpu[1]=ready;
  *(uint64_t *)(cpu+8)=now;
  *(uint32_t *)(cpu+0x10)=ticks;
  cpu[0]=1;
 }
}
