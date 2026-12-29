/* malloc이 할당하는 청크의 크기와 위치, 해제한 청크의 재사용을 확인한다 */
#include <malloc.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static void show(const char *name, void *p, size_t ask, uintptr_t base) {
    printf("%-3s ask %3zu  usable %3zu  offset %3lu\n", name, ask, malloc_usable_size(p), (unsigned long)((uintptr_t)p - base));
}

int main(void) {
    char *a = malloc(24), *b = malloc(24), *c = malloc(100);
    uintptr_t base = (uintptr_t)a, old = (uintptr_t)b;
    show("a", a, 24, base); show("b", b, 24, base); show("c", c, 100, base);
    free(b);
    char *d = malloc(20);                  /* b가 쓰던 청크를 다시 받는다 */
    show("d", d, 20, base);
    printf("d reuses b's address: %s\n", (uintptr_t)d == old ? "yes" : "no");
    free(a); free(c); free(d);
    return 0;
}
