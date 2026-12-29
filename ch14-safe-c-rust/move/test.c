/* 함수를 C로 구현했든 Rust로 구현했든 같은 테스트를 실행한다 */
#include "parse.h"
#include <stdio.h>
#include <string.h>
int main(void) {
    struct { const char *in; int ok; uint32_t n; } t[] = {{"3", 1, 3}, {"999", 1, 999}, {"1000", 0, 0}, {"0", 0, 0}, {"-1", 0, 0}, {"3x", 0, 0}, {"", 0, 0}};
    int bad = 0;
    for (size_t i = 0; i < sizeof t / sizeof *t; i++) {
        uint32_t n = 0; int ok = parse_qty(t[i].in, strlen(t[i].in), &n);
        int pass = ok == t[i].ok && (!ok || n == t[i].n);
        bad += !pass; printf("%-4s \"%s\" -> %s", pass ? "ok" : "FAIL", t[i].in, ok ? "" : "reject\n"); if (ok) printf("%u\n", n);
    }
    printf("%d failed\n", bad);
    return bad != 0;
}
