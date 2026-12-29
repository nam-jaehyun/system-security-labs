/* 합계를 계산해 적립금으로 결제할 수 있는지 확인한다. usage: total old|new 수량 단가 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const int points = 50000;

static int total_old(int qty, int price, int *sum) { *sum = qty * price; return 1; }

static int total_new(long qty, long price, int *sum) {
    if (qty < 1 || qty > 999 || price < 0) return 0;          /* 업무에서 허용하는 범위 */
    return !__builtin_mul_overflow(qty, price, sum);          /* 오버플로가 나면 참을 돌려준다 */
}

int main(int c, char **v) {
    if (c < 4) return 2;
    int sum, ok; char *e1, *e2;
    if (strcmp(v[1], "new")) ok = total_old(atoi(v[2]), atoi(v[3]), &sum);
    else {
        long qty = strtol(v[2], &e1, 10), price = strtol(v[3], &e2, 10);   /* long의 범위를 넘으면 끝값이 되어 아래에서 거부된다 */
        ok = e1 != v[2] && e2 != v[3] && !*e1 && !*e2 && total_new(qty, price, &sum);
    }
    if (!ok) { puts("거부: 수량이나 금액이 허용 범위를 벗어났다"); return 1; }
    printf("합계 %d원, 적립금 %d원: %s\n", sum, points, sum <= points ? "결제했다" : "적립금이 부족하다");
    return 0;
}
