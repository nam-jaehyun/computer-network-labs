#include <stdio.h>
static const int C[4][4] = {{1,1,1,1}, {1,-1,1,-1},     /* A, B */
                            {1,1,-1,-1}, {1,-1,-1,1}};  /* C, D */
int main(void) {
    int d[4] = {1, 1, -1, 0}, s[4] = {0};   /* D: 보내지 않음 */
    for (int i = 0; i < 4; i++)
        for (int k = 0; k < 4; k++) s[k] += d[i] * C[i][k];
    printf("합: %d %d %d %d\n", s[0], s[1], s[2], s[3]);
    for (int i = 0, dot = 0; i < 4; i++, dot = 0) {
        for (int k = 0; k < 4; k++) dot += s[k] * C[i][k];
        printf("%c: %+d/4 = %+d\n", 'A' + i, dot, dot / 4);
    }
}
