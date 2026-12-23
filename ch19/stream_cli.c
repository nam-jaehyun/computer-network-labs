#include "net.h"
int main(int argc,char **argv){
    signal(SIGPIPE,SIG_IGN);
    int fd=connect_to(argc>1?argv[1]:"www.example.com","7700",SOCK_STREAM);
    if(fd<0)return 1;
    const char *a="LOOKUP K7Q2M9\n",*b="LOOKUP P3X8D1\n";
    int result=send_all(fd,a,strlen(a))||send_all(fd,b,strlen(b));shutdown(fd,SHUT_WR);close(fd);return result;
}
