/* 읽기 전용이어야 할 함수 포인터 배열에 쓰면 어떻게 되는지 확인한다 */
#include <signal.h>
#include <stdio.h>
#include <unistd.h>
#include <string.h>
static void price(void) { puts("가격을 보여 준다"); }
static void stock(void) { puts("재고를 보여 준다"); }
static void (*const table[])(void) = {price, stock};
static void on_segv(int n) { const char *t = "SIGSEGV: 읽기 전용 페이지라 쓸 수 없다\n"; if (write(1, t, strlen(t))) _exit(1); _exit(1); }
int main(void) {
    signal(SIGSEGV, on_segv); setvbuf(stdout, 0, _IONBF, 0);
    void (*volatile *slot)(void) = (void (*volatile *)(void))&table[0];
    slot[0]();
    *slot = stock;                          /* 잘못된 쓰기를 재현한다 */
    printf("함수 포인터가 바뀌었다: "); slot[0]();
    return 0;
}
