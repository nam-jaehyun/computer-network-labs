#include "net.h"
int main(void){
    int lfd=server_socket(SOCK_STREAM);if(lfd<0||listen(lfd,8))return 1;
    int fd=accept(lfd,NULL,NULL);if(fd<0)return 1;
    char buf[128];ssize_t n;
    while((n=recv(fd,buf,sizeof buf,0))>0){printf("recv %zd bytes: ",n);fwrite(buf,1,(size_t)n,stdout);}
    close(fd);close(lfd);return n<0;
}
