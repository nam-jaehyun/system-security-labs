/* 주문 금액을 계산한다. 5만 원 이상이면 배송비를 받지 않는다 */
#include <stdio.h>

__attribute__((noinline)) int total(int price, int qty) {
    int sum = price * qty;
    if (sum < 50000)
        sum += 3000;
    return sum;
}

__attribute__((noinline)) int day(const int *prices, int n) {
    int all = 0;
    for (int i = 0; i < n; i++)
        all += total(prices[i], 2);
    return all;
}

int main(void) {
    int prices[3] = {12000, 32000, 8000};
    printf("%d\n", day(prices, 3));
    return 0;
}
