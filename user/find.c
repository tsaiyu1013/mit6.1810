#include "kernel/types.h"
#include "kernel/stat.h"
#include "user/user.h"
#include "kernel/fs.h"
#include "kernel/fcntl.h"

char *
fmtname(char *path)//这里的path 就是绝对路径
{
  static char buf[DIRSIZ + 1];
  char *p;

  // Find first character after last slash.
  for (p = path + strlen(path); p >= path && *p != '/'; p--)
    ;
  p++;

  // Return blank-padded name.
  if (strlen(p) >= DIRSIZ)
    return p;
  memmove(buf, p, strlen(p));
  memset(buf + strlen(p), ' ', DIRSIZ - strlen(p));
  buf[sizeof(buf) - 1] = '\0';
  return buf;
}

char *extract_name_from_path(char *path)
{
  char *p;
  for (p = path + strlen(path); p >= path && *p != '/'; p--)
  ;
  p++;
  return p;
}

int str_is_equal(const char *p,const char *q)
{
  while(*p && *q && *p==*q)
  {
    p++;
    q++;
  }
  if (*p==*q) return 1;
  else return 0;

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

  // fprintf(2, "find path=%s type=%d size=%d\n",
  //       path, st.type, (int)st.size);

  switch (st.type) {
  case T_DEVICE:
  case T_FILE:
    if(strcmp(filename,extract_name_from_path(path))==0)
    {
      printf("%s\n",path);
    }
    //printf("%s %d %d %d\n", fmtname(path), st.type, st.ino, (int)st.size);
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
      //fprintf(2,"the buf is:%s\n",buf);
      //fprintf(2,"the extract_name_from_path buf is:%s\n",extract_name_from_path(buf));
      //fprintf(2,"%d\n",str_is_equal(".",extract_name_from_path(buf)));
      if(strcmp(".",extract_name_from_path(buf)) && strcmp("..",extract_name_from_path(buf)))
      {
        //printf("the buf is:%s\n",buf);
        if(strcmp(filename,extract_name_from_path(buf))==0)
        {
          printf("%s\n",buf);
        }
        if(st.type==T_DIR) find(buf,filename);
      }
      //printf("%s %d %d %d\n", fmtname(buf), st.type, st.ino, (int)st.size);
    }
    break;
  }
  close(fd);
}

int
main(int argc, char *argv[])
{
  if (argc!=3)
  {
    exit(-1);
  }
  else
  {
    find(argv[1],argv[2]);
  }

  // int i;

  // if (argc < 2) {
  //   find(".");
  //   exit(0);
  // }
  // for (i = 1; i < argc; i++)
  //   find(argv[i]);
  exit(0);
}

//只接受find . b 这种三个 参数的
//其余都是退出 返回 -1
//根据ls 改写
//碰到 file 比较名字 如果相同 就print
//如果是dir 不是 . .. 就递归下去
