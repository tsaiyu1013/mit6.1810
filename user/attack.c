#include "kernel/types.h"
#include "kernel/fcntl.h"
#include "user/user.h"
#include "kernel/riscv.h"

int
main(int argc, char *argv[])
{
  char * start=sbrk(20*4096);
  for (int i=0;i<32*4096-12;i++)
  {
    char entry[12]="Here it is: ";
    if(memcmp(start+i,entry,12)==0 && start[i+12]!='\0')
    {
      //printf("%s\n",start+i);
      printf("%s\n",start+i+12);
      // printf("%s\n",start+i+13);
      return 0;
    }


  }
  // Your code here.

  exit(1);
}
