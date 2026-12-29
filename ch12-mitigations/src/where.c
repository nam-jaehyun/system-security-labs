/* 프로그램의 다섯 영역이 메모리의 어느 주소에 놓였는지 출력한다 */
#include <stdio.h>
#include <stdlib.h>
int stock = 100;
int main(void) {
    int qty = 1; void *memo = malloc(32);
    printf("code %-12lx data %-12lx heap %-12lx libc %-12lx stack %lx\n",
           (long)main, (long)&stock, (long)memo, (long)stdout, (long)&qty);
    free(memo);
    return 0;
}
