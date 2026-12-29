/* 커버리지를 보지 않고 무작위 입력만 만든다. 헤더 검사를 통과하는 입력이 몇 개인지 센다 */
#include "coupon.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(void) {
    long total = 10000000, passed = 0; uint8_t b[32]; srandom(1);
    for (long i = 0; i < total; i++) {
        for (int j = 0; j < 32; j += 4) { uint32_t r = (uint32_t)random() ^ (uint32_t)random() << 8; memcpy(b + j, &r, 4); }
        passed += !memcmp(b, "CPN1", 4);
    }
    printf("넣은 입력 %ld개, 헤더 검사를 통과한 입력 %ld개\n", total, passed);
    return 0;
}
