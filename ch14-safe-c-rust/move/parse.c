#include "parse.h"
#include <stdlib.h>
int parse_qty(const char *s, size_t len, uint32_t *out) {
    int n = atoi(s); (void)len;
    if (n > 999) return 0;
    *out = (uint32_t)n;
    return 1;
}
