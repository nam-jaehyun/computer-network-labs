#include <stdio.h>
#include <arpa/inet.h>
int main(int argc, char *argv[]) {
    unsigned char a[16];                            /* 128비트 = 16바이트 */
    char s[INET6_ADDRSTRLEN];
    for (int i = 1; i < argc; i++) {
        if (inet_pton(AF_INET6, argv[i], a) != 1)   /* 문자열 → 128비트 */
            printf("%s -> 잘못된 표기\n", argv[i]);
        else if (inet_ntop(AF_INET6, a, s, sizeof s)) /* 128비트 → 축약형 */
            printf("%s -> %s\n", argv[i], s);
    }
    return 0;
}
