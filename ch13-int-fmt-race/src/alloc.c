/* 주문 기록 n개를 저장할 메모리를 할당한다. 기록을 쓰지는 않고 할당된 크기만 출력한다. usage: alloc old|new 개수 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
struct order { char id[16]; char name[48]; };                 /* 64바이트 */

int main(int c, char **v) {
    if (c < 3) return 2;
    size_t in = strtoul(v[2], 0, 10); uint32_t n = (uint32_t)in;
    printf("필요한 크기 %zu바이트\n", in * sizeof(struct order));
    if (strcmp(v[1], "new")) {
        uint32_t bytes = n * (uint32_t)sizeof(struct order);   /* 32비트 곱셈이라 오버플로가 난다 */
        void *p = malloc(bytes); printf("할당된 크기 %u바이트\n", bytes); free(p);
    } else {
        if (in < 1 || in > 100000) { puts("거부: 1건에서 10만 건 사이가 아니다"); return 1; }
        struct order *p = calloc(in, sizeof *p);               /* 곱이 범위를 넘으면 NULL */
        if (!p) { perror("calloc"); return 1; }
        printf("할당된 크기 %zu바이트\n", in * sizeof *p); free(p);
    }
    return 0;
}
