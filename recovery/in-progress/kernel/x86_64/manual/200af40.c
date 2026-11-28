/* Architectural interrupt return; Pooka's Free Software License. */
__attribute__((naked)) void recovered_200af40(void)
{
 __asm__ volatile(
 ".intel_syntax noprefix\n"
 "cld\npush rax\npush rcx\npush rdx\npush rbx\npush rbp\npush rsi\npush rdi\n"
 "push r8\npush r9\npush r10\npush r11\npush r12\npush r13\npush r14\npush r15\n"
 "mov r12,rsp\nand rsp,-16\ncall recovered_200a5b0\nmov rsp,r12\n"
 "pop r15\npop r14\npop r13\npop r12\npop r11\npop r10\npop r9\npop r8\n"
 "pop rdi\npop rsi\npop rbp\npop rbx\npop rdx\npop rcx\npop rax\niretq\nud2\n"
 ".att_syntax prefix\n");
}
