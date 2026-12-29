/* 구조체의 멤버가 메모리에 어떻게 배치되는지 본다 */
#include <stdio.h>
#include <string.h>

struct item {
    char name[6];
    int price;
    char on_sale;
};

int main(void) {
    struct item a;
    memset(&a, 0, sizeof a);
    strcpy(a.name, "gyul");
    a.price = 12000;                      /* 0x2ee0 */
    a.on_sale = 1;
    printf("size %zu\n", sizeof a);       /* 6 + 4 + 1 = 11이 아니다 */
    return 0;
}
