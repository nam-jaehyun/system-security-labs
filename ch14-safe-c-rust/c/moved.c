/* 배송을 마치고 해제한 주문을 다시 읽는다 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static void ship(char *order) { printf("배송: 주문 길이 %zu바이트\n", strlen(order)); free(order); }
int main(void) {
    char *order = strdup("1001번 감귤");
    if (!order) return 1;
    ship(order);
    printf("기록: 주문 길이 %zu바이트\n", strlen(order));
    return 0;
}
