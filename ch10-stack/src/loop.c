/* 일주일의 판매량을 더한다. 반복 조건이 틀려 한 번 더 반복한다 (Off-by-one) */
#include <stdio.h>

int main(void) {
    int sold[7] = {3, 5, 2, 8, 6, 9, 4};
    int all = 0;
    for (int i = 0; i <= 7; i++)           /* i < 7 이어야 한다 */
        all += sold[i];
    printf("%d\n", all);
    return 0;
}
