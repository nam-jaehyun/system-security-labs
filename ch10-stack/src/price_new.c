/* 고친 뒤: 버퍼의 주소와 크기를 함께 전달하고, 다 들어가지 않으면 거절한다 */
#include <stdio.h>
#include <string.h>

struct item {
    char name[8];
    int price;
};

static int set_name(struct item *it, const char *name) {
    int n = snprintf(it->name, sizeof it->name, "%s", name);
    return n >= 0 && (size_t)n < sizeof it->name;      /* 다 들어갔을 때만 참 */
}

int main(int argc, char **argv) {
    struct item it = {.price = 12000};
    if (!set_name(&it, argc > 1 ? argv[1] : "gyul")) {
        fprintf(stderr, "name too long (max %zu)\n", sizeof it.name - 1);
        return 2;
    }
    printf("%s: %d won\n", it.name, it.price);
    return 0;
}
