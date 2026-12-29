/* 고친 뒤: 소유자는 세션 하나뿐이고, 해제하면 포인터를 NULL로 바꾼다. 화면은 빌려 쓰기만 한다 */
#include <stdio.h>
#include <stdlib.h>

struct cart { char owner[16]; int total; };
struct session { const char *who; struct cart *cart; };       /* cart의 소유자. 장바구니가 없으면 NULL */

static int cart_open(struct session *s, int total) {
    if (s->cart) return -1;                                    /* 이미 있으면 새로 만들지 않는다 */
    s->cart = malloc(sizeof *s->cart);
    if (!s->cart) return -1;
    snprintf(s->cart->owner, sizeof s->cart->owner, "%s", s->who);
    s->cart->total = total;
    return 0;
}

static void cart_close(struct session *s) { free(s->cart); s->cart = NULL; }   /* 두 번 호출해도 된다 */

static void show(const struct session *s) {                    /* 빌려 쓰기만 하고 해제하지 않는다 */
    if (s->cart) printf("%s's screen: %s %d won\n", s->who, s->cart->owner, s->cart->total);
    else printf("%s's screen: empty\n", s->who);
}

int main(void) {
    struct session hana = {.who = "hana"}, duri = {.who = "duri"};
    cart_open(&hana, 12000); show(&hana);
    cart_close(&hana);
    cart_open(&duri, 32000);
    show(&hana); show(&duri);
    cart_close(&hana);                                         /* 한 번 더 해제해도 free(NULL)이다 */
    cart_close(&duri);
    return 0;
}
