/* 쿠폰 파일: "CPN1" + 레코드 수(1바이트) + 레코드들. 레코드 = 종류(1) + 길이(1) + 내용(길이만큼) */
#include <stddef.h>
#include <stdint.h>
struct coupon { char name[16]; int won; int per_person; int free_ship; };
int parse_coupon(const uint8_t *p, size_t n, struct coupon *c);   /* 읽었으면 0, 잘못된 파일이면 -1 */
