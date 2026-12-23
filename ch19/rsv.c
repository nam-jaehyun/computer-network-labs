#include "net.h"
int main(int argc,char **argv){
    if(argc<2||argc>4){fprintf(stderr,"usage: %s CODE [PORT [HOST]]\n",argv[0]);return 2;}
    signal(SIGPIPE,SIG_IGN);
    int fd=connect_to(argc>3?argv[3]:"www.example.com",argc>2?argv[2]:"7700",SOCK_STREAM);
    if(fd<0){perror("connect");return 1;}
    char req[64],res[128];int n=snprintf(req,sizeof req,"LOOKUP %s\n",argv[1]);
    if(n<0||(size_t)n>=sizeof req||send_all(fd,req,(size_t)n)){close(fd);return 1;}
    ssize_t got=recv_line(fd,res,sizeof res);
    if(got>0)fputs(res,stdout);else if(got<0)perror("recv");
    close(fd);return got<=0;
}
