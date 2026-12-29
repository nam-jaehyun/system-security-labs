/* 권한 분리: 부모는 파일을 열고, 내용은 seccomp 필터를 적용한 자식이 읽는다. usage: split 파일…
   내용이 "!open"으로 시작하면 자식이 침해된 것으로 보고 다른 파일을 열어 본다. */
#include <fcntl.h>
#include <seccomp.h>
#include <stdio.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>
static void child(int in, int out) {
    scmp_filter_ctx f = seccomp_init(SCMP_ACT_KILL_PROCESS);
    seccomp_rule_add(f, SCMP_ACT_ALLOW, SCMP_SYS(read), 0); seccomp_rule_add(f, SCMP_ACT_ALLOW, SCMP_SYS(write), 0);
    seccomp_rule_add(f, SCMP_ACT_ALLOW, SCMP_SYS(exit_group), 0);
    if (seccomp_load(f)) _exit(9);
    char b[256]; ssize_t n = read(in, b, sizeof b - 1); if (n < 0) _exit(1);
    b[n] = 0;
    if (!strncmp(b, "!open", 5)) open("/etc/passwd", O_RDONLY);
    int lines = 0; for (ssize_t i = 0; i < n; i++) lines += b[i] == '\n';
    if (write(out, &lines, sizeof lines) < 0) _exit(1);
    _exit(0);
}
int main(int c, char **v) {
    for (int i = 1; i < c; i++) {
        int in = open(v[i], O_RDONLY | O_CLOEXEC), p[2], st, lines = -1; if (in < 0 || pipe(p)) { perror(v[i]); continue; }
        pid_t k = fork(); if (!k) child(in, p[1]);
        close(p[1]); ssize_t n = read(p[0], &lines, sizeof lines); close(p[0]); close(in); waitpid(k, &st, 0);
        if (WIFSIGNALED(st)) printf("%-14s 거부: 자식 프로세스가 %s로 종료됐다\n", v[i], strsignal(WTERMSIG(st)));
        else if (n != sizeof lines || lines < 0 || lines > 255) printf("%-14s 거부: 응답이 올바르지 않다\n", v[i]);
        else printf("%-14s %d줄\n", v[i], lines);
    }
    puts("부모는 계속 실행 중");
    return 0;
}
