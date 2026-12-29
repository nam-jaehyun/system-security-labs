// 캐시에 있는 값과 없는 값을 읽는 시간. 이 프로그램의 배열만 잰다
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <x86intrin.h>
#define N 2001
static uint8_t a[4096] __attribute__((aligned(4096)));
static int cmp(const void *x, const void *y) { return *(uint32_t *)x > *(uint32_t *)y ? 1 : -1; }
static uint32_t once(int flush) {
    unsigned u; volatile uint8_t *p = &a[1024];
    (void)*p;                                   // 캐시에 올린다
    if (flush) _mm_clflush((void *)p);          // 캐시에서 내린다
    _mm_mfence();
    uint64_t t = __rdtscp(&u); (void)*p; uint64_t e = __rdtscp(&u);
    return (uint32_t)(e - t);
}
int main(void) {
    static uint32_t v[2][N];
    for (int i = 0; i < N; i++) for (int f = 0; f < 2; f++) v[f][i] = once(f);
    for (int f = 0; f < 2; f++) { qsort(v[f], N, 4, cmp); printf("%-16s %4u cycles (median of %d)\n", f ? "not in cache" : "in cache", v[f][N / 2], N); }
}
