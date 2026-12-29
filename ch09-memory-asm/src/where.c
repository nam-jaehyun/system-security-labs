/* 변수와 함수가 어느 메모리 영역에 놓이는지 본다. 영역의 이름과 권한은 /proc/self/maps에서 찾는다 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

const char *greeting = "haneul market";   /* 문자열 상수는 읽기 전용 영역에 놓인다 */
int stock = 40;                           /* 초깃값이 있는 전역 변수 (data) */
int sold;                                 /* 초깃값이 없는 전역 변수 (bss) */

static void find(const char *what, const void *p) {
    char line[512], perm[8], path[256];
    unsigned long a = (unsigned long)p, lo, hi;
    FILE *f = fopen("/proc/self/maps", "r");
    while (f && fgets(line, sizeof line, f)) {
        path[0] = 0;
        if (sscanf(line, "%lx-%lx %7s %*s %*s %*s %255s", &lo, &hi, perm, path) >= 3 && lo <= a && a < hi) {
            const char *s = strrchr(path, '/');
            printf("%-14s %#014lx  %s  %s\n", what, a, perm, s ? s + 1 : path[0] ? path : "(이름 없음)");
        }
    }
    if (f) fclose(f);
}

int main(void) {
    int qty = 3;
    int *order = malloc(sizeof *order);
    find("main", main);
    find("\"haneul ...\"", greeting);
    find("stock", &stock);
    find("sold", &sold);
    find("malloc", order);
    find("printf", printf);
    find("qty", &qty);
    free(order);
    return 0;
}
