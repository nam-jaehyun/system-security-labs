/* 직원이 적은 안내 문구를 출력한다. usage: notice old|new 문구 */
#include <stdio.h>
#include <string.h>
int main(int c, char **v) {
    if (c < 3) return 2;
    if (strcmp(v[1], "new")) printf(v[2]);                    /* 문구가 포맷 스트링으로 읽힌다 */
    else printf("%s", v[2]);
    puts("");
    return 0;
}
