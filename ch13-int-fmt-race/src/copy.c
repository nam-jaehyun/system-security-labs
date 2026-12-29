/* 길이를 확인하고 복사한다. 실제로 복사하지는 않고 크기만 출력한다. usage: copy old|new 길이 */
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAX 64

static void would_copy(size_t n) { printf("memcpy에 넘길 크기: %zu\n", n); }

int main(int c, char **v) {
    if (c < 3) return 2;
    setvbuf(stdout, 0, _IONBF, 0);
    if (strcmp(v[1], "new")) {
        int len = atoi(v[2]);
        if (len > MAX) { puts("거부: 너무 길다"); return 1; }
        would_copy(len);                                      /* 음수가 아주 큰 수로 바뀐다 */
    } else {
        char *end; errno = 0; long len = strtol(v[2], &end, 10);
        if (errno || *end || end == v[2] || len < 0 || len > MAX) { puts("거부: 0에서 64 사이가 아니다"); return 1; }
        would_copy((size_t)len);
    }
    return 0;
}
