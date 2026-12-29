/* 널 문자의 크기를 빼고 할당했다 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    const char *name = "gyul-gyul-gyul-gyul-gyul";             /* 24바이트 */
    char *copy = malloc(strlen(name));                         /* 25가 필요하다 */
    if (!copy) return 1;
    strcpy(copy, name);
    puts(copy);
    free(copy);
    return 0;
}
