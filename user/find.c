#include "kernel/types.h"
#include "kernel/stat.h"
#include "user/user.h"
#include "kernel/fs.h"
#include "kernel/fcntl.h"
#include "kernel/param.h"

int is_exec=0;
char **cmd_argv;
void run_command(char *path)
{
  int pid=fork();
  if(pid==0)
  {
    char *args[MAXARG];
    int i;
    for(i=0;cmd_argv[i]!=0;i++) args[i]=cmd_argv[i];
    args[i]=path;
    args[i+1]=0;
    exec(args[0],args);
    exit(1);
  }
  else if(pid>0)
  {
    wait(0);
  }
  else
  {
    fprintf(2,"fork failed\n");
  }
}



char *extract_name_from_path(char *path)
{
  char *p;
  for (p = path + strlen(path); p >= path && *p != '/'; p--)
  ;
  p++;
  return p;
}

void
find(char *path,const char* filename)
{
  char buf[512], *p;
  int fd;
  struct dirent de;
  struct stat st;

  if ((fd = open(path, O_RDONLY)) < 0) {
    fprintf(2, "ls: cannot open %s\n", path);
    return;
  }

  if (fstat(fd, &st) < 0) {
    fprintf(2, "ls: cannot stat %s\n", path);
    close(fd);
    return;
  }
  switch (st.type) {
  case T_DEVICE:
  case T_FILE:
    if(strcmp(filename,extract_name_from_path(path))==0) 
    {
      if(is_exec) run_command(path);
      printf("%s\n",path);
    }
    break;

  case T_DIR:
    if (strlen(path) + 1 + DIRSIZ + 1 > sizeof buf) {
      printf("ls: path too long\n");
      break;
    }
    strcpy(buf, path);
    p = buf + strlen(buf);
    *p++ = '/';
    //逐个遍历当前目录下的条目
    while (read(fd, &de, sizeof(de)) == sizeof(de)) {
      if (de.inum == 0)
        continue;
      memmove(p, de.name, DIRSIZ);
      p[DIRSIZ] = 0;
      if (stat(buf, &st) < 0) {
        printf("ls: cannot stat %s\n", buf);
        continue;
      }
      if(strcmp(".",extract_name_from_path(buf)) && strcmp("..",extract_name_from_path(buf)))
      {
        if(strcmp(filename,extract_name_from_path(buf))==0) 
        {
          if (is_exec) run_command(buf);
          printf("%s\n",buf);
        }
        if(st.type==T_DIR) find(buf,filename);
      }
    }
    break;
  }
  close(fd);
}

int
main(int argc, char *argv[])
{
  if (argc<3)
  {
    exit(-1);
  }
  else if(argc==3)
  {
    find(argv[1],argv[2]);
  }
  else if(strcmp(argv[3],"-exec")==0)
  {
    is_exec=1;
    cmd_argv=&argv[4];
    find(argv[1],argv[2]);
    //exec 函数
    //对于每一个找到的文件执行命名
    //其实就是打印每一个文件之前都要先执行echo 之后的内容 再打印
    //其实没有问题 对吗
  }


  exit(0);
}

//只接受find . b 这种三个 参数的
//其余都是退出 返回 -1
//根据ls 改写
//碰到 file 比较名字 如果相同 就print
//如果是dir 不是 . .. 就递归下去
