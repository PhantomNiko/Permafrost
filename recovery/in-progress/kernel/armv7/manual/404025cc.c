void *recovered_404025cc(void *dest,int value,size_t count){
 unsigned char *d=dest;unsigned char byte=(unsigned char)value;
 while(count && ((uintptr_t)d&3)){*d++=byte;--count;}
 uint32_t word=0x01010101U*byte;
 while(count>=16){uint32_t *out=(uint32_t *)d;out[0]=word;out[1]=word;out[2]=word;out[3]=word;d+=16;count-=16;}
 while(count>=4){*(uint32_t *)d=word;d+=4;count-=4;}
 while(count--)*d++=byte;
 return dest;
}
