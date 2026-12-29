/* 프로그램이 스스로 접근할 폴더를 제한한다(Landlock). work/in은 읽기, work/out은 쓰기만 */
#define _GNU_SOURCE
#include <errno.h>
#include <fcntl.h>
#include <linux/landlock.h>
#include <stdio.h>
#include <string.h>
#include <sys/prctl.h>
#include <sys/syscall.h>
#include <unistd.h>
#define R (LANDLOCK_ACCESS_FS_READ_FILE | LANDLOCK_ACCESS_FS_READ_DIR)
#define W (LANDLOCK_ACCESS_FS_WRITE_FILE | LANDLOCK_ACCESS_FS_MAKE_REG | LANDLOCK_ACCESS_FS_TRUNCATE)
static void allow(int set, const char *dir, __u64 what) {
    struct landlock_path_beneath_attr p = {.allowed_access = what, .parent_fd = open(dir, O_PATH | O_CLOEXEC)};
    if (syscall(SYS_landlock_add_rule, set, LANDLOCK_RULE_PATH_BENEATH, &p, 0)) perror(dir);
    close(p.parent_fd);
}
static void attempt(const char *path, int flags) {
    int fd = open(path, flags, 0600);
    printf("%-6s %-16s %s\n", flags == O_RDONLY ? "read" : "write", path, fd >= 0 ? "ok" : strerror(errno));
    if (fd >= 0) close(fd);
}
int main(void) {
    printf("Landlock ABI %ld\n", syscall(SYS_landlock_create_ruleset, NULL, 0, LANDLOCK_CREATE_RULESET_VERSION));
    struct landlock_ruleset_attr a = {.handled_access_fs = R | W};
    int set = (int)syscall(SYS_landlock_create_ruleset, &a, sizeof a, 0);
    allow(set, "work/in", R); allow(set, "work/out", W);
    prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
    if (syscall(SYS_landlock_restrict_self, set, 0)) { perror("restrict"); return 1; }
    attempt("work/in/a.txt", O_RDONLY); attempt("work/in/a.txt", O_WRONLY);
    attempt("work/out/b.txt", O_WRONLY | O_CREAT); attempt("work/key.txt", O_RDONLY); attempt("/etc/passwd", O_RDONLY);
    return 0;
}
