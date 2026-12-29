/* 두 스레드가 재고를 100만 개씩 판다. usage: count old|new */
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <string.h>
static volatile int stock = 2000000; static atomic_int safe = 2000000; static int fixed;
static void *sell(void *a) {
    for (int i = 0; i < 1000000; i++)
        if (fixed) atomic_fetch_sub(&safe, 1);                /* 나눌 수 없는 한 번의 연산이다 */
        else stock = stock - 1;                               /* 읽고, 빼고, 쓴다 */
    return a;
}
int main(int c, char **v) {
    pthread_t t[2]; fixed = c > 1 && !strcmp(v[1], "new");
    for (int i = 0; i < 2; i++) pthread_create(&t[i], 0, sell, 0);
    for (int i = 0; i < 2; i++) pthread_join(t[i], 0);
    printf("남은 재고 %d개\n", fixed ? safe : stock);
    return 0;
}
