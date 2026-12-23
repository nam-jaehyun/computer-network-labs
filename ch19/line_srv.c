#include "net.h"
int main(void){
    int lfd=server_socket(SOCK_STREAM);if(lfd<0||listen(lfd,8))return 1;
    int fd=accept(lfd,NULL,NULL);if(fd<0)return 1;
    char buf[128];ssize_t n;
    while((n=recv_line(fd,buf,sizeof buf))>0)printf("line %zd bytes: %s",n,buf);
    if(n<0)perror("recv_line");
    close(fd);close(lfd);return n<0;
}
