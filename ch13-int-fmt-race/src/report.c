/* 보고서를 work/report.txt에 쓴다. usage: report old|new
   PAUSE=1이면 확인과 쓰기 사이에서 1초 기다린다(사이에 파일이 바뀌는 상황을 확인하기 위한 시험용). */
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>
#define PATH "work/report.txt"
static void gap(void) { if (getenv("PAUSE")) sleep(1); }

static int open_old(void) {
    struct stat s;
    if (lstat(PATH, &s)) return -1;                           /* 경로를 확인하고 */
    if (!S_ISREG(s.st_mode)) { errno = EINVAL; return -1; }
    gap();
    return open(PATH, O_WRONLY | O_TRUNC);                    /* 같은 경로를 다시 해석해 연다 */
}
static int open_new(void) {
    struct stat s; gap();
    int fd = open(PATH, O_WRONLY | O_NOFOLLOW);               /* 먼저 열고 */
    if (fd < 0) return -1;
    if (fstat(fd, &s) || !S_ISREG(s.st_mode) || s.st_nlink != 1) { close(fd); errno = EINVAL; return -1; }
    return ftruncate(fd, 0) ? -1 : fd;                        /* 연 파일을 확인한 뒤에 비운다 */
}
int main(int c, char **v) {
    if (c < 2) return 2;
    int fd = strcmp(v[1], "new") ? open_old() : open_new();
    if (fd < 0) { perror("거부"); return 1; }
    puts("보고서를 썼다");
    return dprintf(fd, "오늘 매출 보고서\n") < 0;
}
