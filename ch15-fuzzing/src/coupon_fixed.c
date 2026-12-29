#include "coupon.h"
#include <string.h>
int parse_coupon(const uint8_t *p, size_t n, struct coupon *c) {
    memset(c, 0, sizeof *c);
    if (n < 5 || memcmp(p, "CPN1", 4)) return -1;              /* 헤더 */
    size_t at = 5;
    for (int i = 0; i < p[4]; i++) {
        if (at + 2 > n) return -1;
        uint8_t type = p[at], len = p[at + 1]; const uint8_t *v = p + at + 2;
        if (at + 2 + len > n) return -1;
        if (type == 1) {                                       /* 이름 */
            if (len >= sizeof c->name) return -1;
            memcpy(c->name, v, len);
        } else if (type == 2) {                                /* 할인 금액, 2바이트 */
            if (len != 2) return -1;
            c->won = v[0] << 8 | v[1];
        } else if (type == 3 && len == 2) {                    /* 전체 수량, 나누어 줄 사람 수 */
            if (v[1] == 0) return -1;
            c->per_person = v[0] / v[1];
        } else if (type == 4 && len == 8 && !memcmp(v, "FREESHIP", 8)) {
            c->free_ship = 1;
        }
        at += 2 + (size_t)len;
    }
    return 0;
}
