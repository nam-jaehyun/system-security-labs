/* 정해 둔 디렉터리 안의 파일만 연다. usage: inside old|new 이름 */
#define _GNU_SOURCE
#include <errno.h>
#include <fcntl.h>
#include <linux/openat2.h>
#include <stdio.h>
#include <string.h>
#include <sys/syscall.h>
#include <unistd.h>
int main(int c, char **v) {
    if (c < 3) return 2;
    int fd, dir = open("work/box", O_DIRECTORY | O_PATH);
    if (strcmp(v[1], "new")) fd = openat(dir, v[2], O_RDONLY);
    else {
        struct open_how h = {.flags = O_RDONLY, .resolve = RESOLVE_BENEATH | RESOLVE_NO_SYMLINKS};
        fd = (int)syscall(SYS_openat2, dir, v[2], &h, sizeof h);
    }
    if (fd < 0) { printf("%-14s 거부: %s\n", v[2], strerror(errno)); return 1; }
    char b[64] = ""; ssize_t n = read(fd, b, sizeof b - 1); if (n > 0) b[strcspn(b, "\n")] = 0;
    printf("%-14s 읽었다: %s\n", v[2], b);
    return 0;
}
