/* 사용한 비밀번호를 지운다. 최적화하면 memset이 사라지는지 어셈블리로 확인한다 */
#include <string.h>
#include <unistd.h>

void check(const char *in) {
    char pw[32] = {0};
    strncpy(pw, in, sizeof pw - 1);
    write(1, pw, 4);
#ifdef SAFE
    explicit_bzero(pw, sizeof pw);        /* 최적화해도 없어지지 않는다 */
#else
    memset(pw, 0, sizeof pw);             /* 뒤에 읽는 곳이 없어 컴파일러가 없앨 수 있다 */
#endif
}

int main(void) { check("demo"); return 0; }
