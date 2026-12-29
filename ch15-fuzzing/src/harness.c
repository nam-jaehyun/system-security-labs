/* 하네스: 퍼저가 만든 입력을 대상 함수에 전달한다 */
#include "coupon.h"
int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
    struct coupon c;
    parse_coupon(data, size, &c);
    return 0;
}
