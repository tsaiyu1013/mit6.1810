#include "kernel/types.h"
#include "user/user.h"
#include "kernel/fcntl.h"




static void split_and_find_digits(const char* buf)
{
    int left=-1;
    int right=-1;
    for(int i=0;i<strlen(buf)+1;i++)
    {
        if(i==strlen(buf) ||buf[i]==' '||buf[i]=='-' ||buf[i]== '\r'||
        buf[i]=='\t'|| buf[i]=='\n'|| buf[i]=='.'||buf[i]== '/'||buf[i]== ',')
        {
            left=right;
            right=i;
            if (right>1+left)
            {
                int is_digit=1;
                for(int substring_index=left+1;substring_index<right;substring_index++)
                {
                    if (buf[substring_index]<'0' || buf[substring_index]>'9')
                    {
                        is_digit=0;
                        break;
                    }
                }
                if(is_digit)
                {
                    char substring[right-left-1+1];
                    memcpy(substring,buf+left+1,right-left-1);
                    substring[right-left-1]='\0';
                    if(atoi(substring)%6==0 || atoi(substring)%5==0){printf("%d\n",atoi(substring));}
                }
            }
        }
    }
}

static void standard_input_handling(const char* standard_input)
{
    split_and_find_digits(standard_input);
}

static void single_file_handling(const char* filename)
{
    int fd=open(filename,O_RDONLY);
    char buf[2048]={0};//假定文件大小小于2048字节 显式初始化 不然数组类的值不确定
    if(fd<0){printf("cannot open %s\n",filename);}
    else
    {
        read(fd,buf,sizeof(buf)-1);//读入到buf
        buf[2047]='\0';
        split_and_find_digits(buf);
    }

}

int main(int argc,char* argv[])
{
    if (argc==1)//依靠标准输出来处理
    {
        char buf[2048]={0};//假定文件大小小于2048字节
        read(0,buf,sizeof(buf)-1);
        buf[2047]='\0';
        standard_input_handling(buf);
    }
    else//多个文件需要读取
    {
        for(int i=1;i<argc;i++)
        {
            single_file_handling(argv[i]);            //单个文件读取
        }
    }
    exit(0);
}
