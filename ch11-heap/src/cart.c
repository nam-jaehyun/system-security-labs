/* 고치기 전: 장바구니를 해제한 뒤에도 예전 주소로 화면을 출력한다 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct cart { char owner[16]; int total; };

static struct cart *cart_new(const char *owner, int total) {
    struct cart *c = malloc(sizeof *c);
    if (!c) exit(1);
    snprintf(c->owner, sizeof c->owner, "%s", owner);
    c->total = total;
    return c;
}

static void cart_cancel(struct cart *c) { free(c); }          /* 호출한 쪽의 포인터는 그대로 남는다 */
static void show(const char *who, const struct cart *c) { printf("%s's screen: %s %d won\n", who, c->owner, c->total); }

int main(void) {
    struct cart *hana = cart_new("hana", 12000);
    show("hana", hana);
    cart_cancel(hana);                                         /* hana가 장바구니를 비웠다 */
    struct cart *duri = cart_new("duri", 32000);               /* duri가 새로 담았다 */
    show("hana", hana);                                        /* 예전 주소로 출력한다 */
    free(duri);
    return 0;
}
