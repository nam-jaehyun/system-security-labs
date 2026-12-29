/* 번호로 기능을 고른다. 2번 항목에 타입이 다른 함수를 잘못 등록했다 */
#include <stdio.h>
#include <stdlib.h>
static int price(int id) { printf("상품 %d: 18000원\n", id); return 0; }
static int stock(int id) { printf("상품 %d: 100개\n", id); return 0; }
static void close_books(void) { puts("[직원 전용] 오늘 정산을 마감했다"); }
typedef int (*handler)(int);
static handler menu[] = {price, stock, (handler)close_books};
int main(int c, char **v) {
    int n = c > 1 ? atoi(v[1]) : 0;
    if (n < 0 || n > 2) return 2;
    menu[n](7);
    return 0;
}
