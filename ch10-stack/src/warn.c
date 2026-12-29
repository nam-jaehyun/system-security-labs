/* 컴파일러 경고로 찾을 수 있는 오류 세 가지 */
#include <stdio.h>
#include <string.h>

void a(void) { char code[4]; strcpy(code, "gyul"); puts(code); }
void b(const char *s) { char name[8]; strncpy(name, s, strlen(s)); puts(name); }
void c(void) { char buf[8]; sprintf(buf, "item-%d", 12000); puts(buf); }
