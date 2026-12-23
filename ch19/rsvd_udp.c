#include "net.h"
int main(void){
    int fd=server_socket(SOCK_DGRAM);if(fd<0){perror("bind");return 1;}
    for(;;){struct sockaddr_storage peer;socklen_t alen=sizeof peer;char req[128];
        ssize_t n=recvfrom(fd,req,sizeof req-1,0,(struct sockaddr*)&peer,&alen);
        if(n<0){if(errno==EINTR)continue;perror("recvfrom");break;}
        req[n]=0;const char *r=lookup(req);
        if(sendto(fd,r,strlen(r),0,(struct sockaddr*)&peer,alen)<0)perror("sendto");
    }close(fd);return 1;
}
