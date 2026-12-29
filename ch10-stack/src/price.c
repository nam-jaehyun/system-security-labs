/* 고치기 전: 상품 이름의 길이를 확인하지 않고 복사한다 */
#include <stdio.h>
#include <string.h>

struct item {
    char name[8];        /* 영문자 일곱 개와 NUL 문자까지 */
    int price;           /* name의 바로 뒤에 저장된다 */
};

static void label(const char *name) {
    struct item it;
    it.price = 12000;
    strcpy(it.name, name);                 /* NUL 문자가 나올 때까지 복사한다 */
    printf("%s: %d won\n", it.name, it.price);
}

int main(int argc, char **argv) {
    setbuf(stdout, NULL);
    label(argc > 1 ? argv[1] : "gyul");
    return 0;
}
