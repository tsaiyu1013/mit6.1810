#include "kernel/types.h"
#include "user/user.h"
#include "kernel/fcntl.h"

void memdump(char *fmt, char *data, int len);

int
main(int argc, char *argv[])
{
  if (argc == 1) {
    printf("Example 1:\n");
    int a[2] = {61810, 2026};
    memdump("ii", (char *)a, sizeof(a));

    printf("Example 2:\n");
    memdump("S", "a string", sizeof("a string"));

    printf("Example 3:\n");
    char *s = "another";
    memdump("s", (char *)&s, sizeof(s));

    struct sss {
      char *ptr;
      int num1;
      short num2;
      char byte;
      char bytes[8];
    } example;

    example.ptr = "hello";
    example.num1 = 1819438967;
    example.num2 = 100;
    example.byte = 'z';
    strcpy(example.bytes, "xyzzy");

    printf("Example 4:\n");
    memdump("pihcS", (char *)&example, sizeof(example));

    printf("Example 5:\n");
    memdump("sccccc", (char *)&example, sizeof(example));
  } else if (argc == 2) {
    // format in argv[1], up to 512 bytes of data from standard input.
    char data[512];
    int n = 0;
    memset(data, '\0', sizeof(data));
    while (n < sizeof(data)) {
      int nn = read(0, data + n, sizeof(data) - n);
      if (nn <= 0)
        break;
      n += nn;
    }
    memdump(argv[1], data, n);
  } else {
    printf("Usage: memdump [format]\n");
    exit(1);
  }
  exit(0);
}

void
memdump(char *fmt, char *data, int len)
{
  //fmt  i p h c s S
  //如果剩余长度不够
  //f a format character would require 
  //more bytes than remain (for example an i that needs 4 bytes 
  //when only 2 are left), memdump() must print
  //memdump: not enough data for 'X'
  int data_index=0;
  for(int i=0;i<strlen(fmt);i++)
  {
    if(fmt[i]=='i')
    {
      if(data_index+3<len)
      {
        int result=0;
        for(int i=0;i<4;i++)
        {
          int a=data[data_index+i];
          result+=a<<(i*8);
        }
        printf("%d\n",result);
        data_index+=4;
      }
      else
      {
        printf("memdump: not enough data for '%c'\n",fmt[i]);
        exit(0);
      }

    }
    else if(fmt[i]=='p')
    {
      if(data_index+7<len)
      {
        for(int i=0;i<8;i++)
        {
          int a=data[data_index+7-i];
          printf("%x",a);
        }
        printf("\n");
        data_index+=8;
      }
      else
      {
        printf("memdump: not enough data for '%c'\n",fmt[i]);
        exit(0);
      }
    }
    else if(fmt[i]=='h')
    {
      if(data_index+1<len)
      {
        int result=0;
        for(int i=0;i<2;i++)
        {
          int a=data[data_index+i];
          result+=a<<(i*8);
        }
        printf("%d\n",result);
        data_index+=2;
      }
      else
      {
        printf("memdump: not enough data for '%c'\n",fmt[i]);
        exit(0);
      }
    }
    else if(fmt[i]=='c')
    {
      if(data_index<len)
      {
        printf("%c\n",data[data_index]);
        data_index+=1;
      }
      else
      {
        printf("memdump: not enough data for '%c'\n",fmt[i]);
        exit(0);
      }
    }
    else if(fmt[i]=='s')
    {
      if(data_index+7<len)
      {
        uint64 p=0;
        for(int i=0;i<8;i++)
        {
          uint64 a=data[data_index+i];
          p+=a<<(8*i);
        }
        printf("%s\n",(char*)p);
        data_index+=8;
      }
      else
      {
        printf("memdump: not enough data for '%c'\n",fmt[i]);
        exit(0);
      }
    }
    else if(fmt[i]=='S')//打印剩余字节直到'\0'
    {
      while(data_index<len && data[data_index]!='\0')
      {
        printf("%c",data[data_index]);
        data_index+=1;
      }
      printf("\n");
    }
    else{exit(-1);}
  }




  // Your code here.  `data` holds `len` valid bytes.

}
