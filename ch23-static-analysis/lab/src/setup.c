/* 압축한 데이터가 든 설치 프로그램을 흉내 낸다. 아무것도 설치하지 않는다 */
#include <stdio.h>
extern const unsigned char data[]; extern const unsigned size;
int main(void) { printf("setup: %u bytes inside, first %02x\n", size, data[0]); return 0; }
