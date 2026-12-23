#ifndef NET_H
#define NET_H
#include <sys/socket.h>
#include <netdb.h>
#include <netinet/in.h>
#include <unistd.h>
#include <errno.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <signal.h>
static inline int send_all(int fd,const char *buf,size_t len){
    while(len){ssize_t n=send(fd,buf,len,0);
        if(n<0&&errno==EINTR)continue;
        if(n<=0)return -1;
        buf+=n;len-=(size_t)n;
    }return 0;
}
static inline ssize_t recv_line(int fd,char *buf,size_t size){
    if(size<2){errno=EINVAL;return -1;}
    size_t len=0;
    while(len<size-1){
        ssize_t n=recv(fd,buf+len,1,0);
        if(n<0&&errno==EINTR)continue;
        if(n<0)return -1;
        if(n==0){buf[len]=0;if(len){errno=EPROTO;return -1;}return 0;}
        if(buf[len++]=='\n'){buf[len]=0;return (ssize_t)len;}
    }
    buf[len]=0;errno=EMSGSIZE;return -1;
}
static inline const char *lookup(const char *req){
    return !strcmp(req,"LOOKUP K7Q2M9\n")?"OK K7Q2M9 JEJU 2026-12-24 2\n":"NOTFOUND\n";
}
static inline int server_socket(int type){
    int fd=socket(AF_INET,type,0),on=1;
    if(fd<0)return -1;
    setsockopt(fd,SOL_SOCKET,SO_REUSEADDR,&on,sizeof on);
    struct sockaddr_in addr={0};
    addr.sin_family=AF_INET;addr.sin_addr.s_addr=htonl(INADDR_ANY);addr.sin_port=htons(7700);
    if(bind(fd,(struct sockaddr*)&addr,sizeof addr)<0){close(fd);return -1;}
    return fd;
}
static inline int connect_to(const char *host,const char *port,int type){
    struct addrinfo hints={0},*list=NULL;hints.ai_family=AF_INET;hints.ai_socktype=type;
    int err=getaddrinfo(host,port,&hints,&list);
    if(err){fprintf(stderr,"%s\n",gai_strerror(err));return -1;}
    int fd=-1;
    for(struct addrinfo *p=list;p;p=p->ai_next){
        fd=socket(p->ai_family,p->ai_socktype,p->ai_protocol);
        if(fd>=0&&connect(fd,p->ai_addr,p->ai_addrlen)==0)break;
        if(fd>=0)close(fd);
        fd=-1;
    }freeaddrinfo(list);return fd;
}
#endif
