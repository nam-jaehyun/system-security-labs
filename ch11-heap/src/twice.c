/* 오류 처리 경로에서 한 번, 끝에서 또 한 번 해제한다 */
#include <stdio.h>
#include <stdlib.h>

static int save(char *buf, int ok) {
    if (!ok) { free(buf); return -1; }                         /* 실패하면 여기서 해제한다 */
    return 0;
}

int main(int argc, char **argv) {
    (void)argv;
    char *buf = malloc(64);
    if (!buf) return 1;
    snprintf(buf, 64, "order 1001");
    if (save(buf, argc > 9) < 0) puts("save failed");
    free(buf);                                                 /* 호출한 쪽도 해제한다 */
    return 0;
}
