 #include "kernel/types.h"
 #include "user/user.h"
int main(int argc,char *argv[])
{
    if (argc!=2){return -1;}
    pause(atoi(argv[1]));
    return 0;
}