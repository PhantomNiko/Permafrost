void *recovered_40401e3c(void *dest,const void *src,size_t count){
 unsigned char *d=dest;const unsigned char *s=src;
 if((((uintptr_t)d^(uintptr_t)s)&3)==0){
  while(count && ((uintptr_t)d&3)){*d++=*s++;--count;}
  while(count>=16){
   ((uint32_t *)d)[0]=((const uint32_t *)s)[0];
   ((uint32_t *)d)[1]=((const uint32_t *)s)[1];
   ((uint32_t *)d)[2]=((const uint32_t *)s)[2];
   ((uint32_t *)d)[3]=((const uint32_t *)s)[3];
   d+=16;s+=16;count-=16;
  }
  while(count>=4){*(uint32_t *)d=*(const uint32_t *)s;d+=4;s+=4;count-=4;}
 }
 while(count--)*d++=*s++;
 return dest;
}
