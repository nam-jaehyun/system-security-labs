/* 쿠폰 문구를 만든다. 취약점은 없다. 빌드 설정에 따라 보호 기능이 달라지는지만 확인한다 */
#include <stdio.h>
#include <string.h>
int main(int c, char **v) {
    char code[16], line[64]; int won = 0;
    if (c < 3 || strlen(v[1]) >= sizeof code || sscanf(v[2], "%d", &won) != 1) { fprintf(stderr, "usage: coupon 코드 금액\n"); return 2; }
    strcpy(code, v[1]);
    snprintf(line, sizeof line, "%s: %d원 할인", code, won); puts(line);
    return 0;
}
