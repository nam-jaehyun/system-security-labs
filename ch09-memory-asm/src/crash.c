/* 없는 상품을 찾으면 비정상 종료한다. 어디서 왜 종료되는지 디버거로 찾는다 */
#include <stdio.h>
#include <string.h>

struct item { const char *name; int price; };
static const struct item items[] = {{"gyul", 12000}, {"rice", 32000}};

static const struct item *find(const char *name) {
    for (size_t i = 0; i < sizeof items / sizeof *items; i++)
        if (strcmp(items[i].name, name) == 0) return &items[i];
    return NULL;
}

static int price_of(const char *name) {
    const struct item *it = find(name);
    return it->price;                     /* 찾지 못하면 it은 NULL이다 */
}

int main(void) {
    setbuf(stdout, NULL);
    printf("%d\n", price_of("gyul"));
    printf("%d\n", price_of("milk"));
    return 0;
}
