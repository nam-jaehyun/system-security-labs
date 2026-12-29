/* 주문을 처리할 때마다 할당한 버퍼를 해제하지 않는다 */
#include <stdio.h>
#include <stdlib.h>

static int handle(int id) {
    char *buf = malloc(1024);
    if (!buf) return 0;
    return snprintf(buf, 1024, "order %d", id);                /* buf를 해제하지 않고 반환한다 */
}

int main(void) {
    int n = 0;
    for (int i = 0; i < 100; i++) n += handle(i);
    printf("%d bytes written\n", n);
    return 0;
}
