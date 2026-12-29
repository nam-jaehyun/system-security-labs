/* realloc으로 목록을 늘리면 주소가 바뀔 수 있는데, 예전 주소를 계속 쓴다 */
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n = 4, *price = malloc(n * sizeof *price);
    if (!price) return 1;
    for (int i = 0; i < n; i++) price[i] = 1000 * (i + 1);
    int *first = &price[0];                                    /* 첫 상품의 주소를 저장한다 */
    int *more = realloc(price, 100000 * sizeof *more);         /* 늘리면 주소가 바뀐다 */
    if (!more) { free(price); return 1; }
    printf("first price: %d\n", *first);
    free(more);
    return 0;
}
