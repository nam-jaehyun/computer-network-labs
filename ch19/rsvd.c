#include "net.h"
static void serve(int fd){
    char req[128];ssize_t n=recv_line(fd,req,sizeof req);
    if(n>0){const char *r=lookup(req);if(send_all(fd,r,strlen(r)))perror("send");}
    else if(n<0)perror("recv");
    close(fd);
}
int main(void){
    signal(SIGPIPE,SIG_IGN);
#ifdef FORK_SERVER
    signal(SIGCHLD,SIG_IGN);
#endif
    int lfd=server_socket(SOCK_STREAM);if(lfd<0){perror("bind");return 1;}
    if(listen(lfd,8)<0){perror("listen");close(lfd);return 1;}
    puts("rsvd: listening on port 7700");fflush(stdout);
    for(;;){
        int cfd=accept(lfd,NULL,NULL);
        if(cfd<0){if(errno==EINTR)continue;perror("accept");break;}
#ifdef FORK_SERVER
        pid_t p=fork();
        if(p==0){close(lfd);serve(cfd);_exit(0);}
        if(p<0)perror("fork");
        close(cfd);
#else
        serve(cfd);
#endif
    }
    close(lfd);return 1;
}
