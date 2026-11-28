void *recovered_404020c0(void *dest,const void *src,size_t count){
 unsigned char *d=dest;const unsigned char *s=src;
 if(d==s)return dest;
 if((uintptr_t)d<(uintptr_t)s)return recovered_40401e3c(dest,src,count);
 d+=count;s+=count;
 if((((uintptr_t)d^(uintptr_t)s)&3)==0){
  while(count && ((uintptr_t)d&3)){*--d=*--s;--count;}
  while(count>=4){d-=4;s-=4;*(uint32_t *)d=*(const uint32_t *)s;count-=4;}
 }
 while(count--)*--d=*--s;
 return dest;
}
