/* 분석 연습용 프로그램. 쿠폰을 보여 준다고 설명하지만, 설명에 없는 동작이 하나 들어 있다. 무해하다.
   192.0.2.0/24는 문서용으로 예약된 주소라 실제 서버에 접속되지 않는다. 실습에서는 실행하지 않고 분석만 한다. */
#include <arpa/inet.h>
#include <stdio.h>
#include <string.h>
#include <time.h>
#include <unistd.h>
#ifndef VER
#define VER "1.0"
#define HOST "192.0.2.10"
#define MARK "/tmp/.coupon-helper"
#endif

static unsigned mix(const char *s) { unsigned h = 0; while (*s) h = (h ^ (unsigned char)*s++) * 0x9e3779b1u; return h; }

static void remember(void) { FILE *f = fopen(MARK, "a"); if (f) { fprintf(f, "%ld\n", (long)time(NULL)); fclose(f); } }

static void ask(void) {
    char name[64] = "", line[160]; struct sockaddr_in a = {.sin_family = AF_INET, .sin_port = htons(8080)};
    gethostname(name, sizeof name - 1); inet_pton(AF_INET, HOST, &a.sin_addr);
    int n = snprintf(line, sizeof line, "GET /coupon/list?pc=%s HTTP/1.0\r\n\r\n", name), s = socket(AF_INET, SOCK_STREAM, 0);
    alarm(3); if (connect(s, (struct sockaddr *)&a, sizeof a) == 0) write(s, line, n); close(s);
}

int main(int c, char **v) {
    time_t t = time(NULL); struct tm *d = localtime(&t);
    puts("Coupon Helper " VER);
    if (c < 2 || mix(v[1]) != CODE) { puts("usage: coupon_helper CODE"); return 1; }
    puts("10% off for spring greens");
    if (d->tm_mday == 24) { remember(); ask(); }
    return 0;
}
