/* 원소가 네 개인 배열에서 인덱스 n의 가격을 출력한다 */
#include <stdio.h>
#include <stdlib.h>
int main(int c, char **v) {
    int price[4] = {18000, 9000, 390000, 4500};
    int n = c > 1 ? atoi(v[1]) : 0;
    printf("%d번 상품 %d원\n", n, price[n]);
    return 0;
}
