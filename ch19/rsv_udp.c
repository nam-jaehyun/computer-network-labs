#include "net.h"
#include <sys/time.h>
int main(int argc,char **argv){
    if(argc<2||argc>4)return 2;
    int fd=connect_to(argc>3?argv[3]:"www.example.com",argc>2?argv[2]:"7700",SOCK_DGRAM);
    if(fd<0)return 1;
    struct timeval timeout={2,0};
    if(setsockopt(fd,SOL_SOCKET,SO_RCVTIMEO,&timeout,sizeof timeout)){close(fd);return 1;}
    char req[64],res[128];int n=snprintf(req,sizeof req,"LOOKUP %s\n",argv[1]);
    if(n<0||(size_t)n>=sizeof req||send(fd,req,(size_t)n,0)!=n){close(fd);return 1;}
    ssize_t got=recv(fd,res,sizeof res-1,0);
    if(got<0)perror("recvfrom");else{res[got]=0;puts(res);}
    close(fd);return got<0;
}
