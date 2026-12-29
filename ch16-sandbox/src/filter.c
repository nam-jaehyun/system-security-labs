/* 준비를 마친 뒤 seccomp 필터로 시스템 콜 세 개만 허용한다. usage: filter errno|kill */
#include <fcntl.h>
#include <seccomp.h>
#include <stdio.h>
#include <string.h>
#include <errno.h>
#include <unistd.h>
static void say(const char *s) { if (write(1, s, strlen(s)) < 0) _exit(3); }
int main(int c, char **v) {
    int kill = c > 1 && !strcmp(v[1], "kill");
    scmp_filter_ctx f = seccomp_init(kill ? SCMP_ACT_KILL_PROCESS : SCMP_ACT_ERRNO(EPERM));
    seccomp_rule_add(f, SCMP_ACT_ALLOW, SCMP_SYS(read), 0);
    seccomp_rule_add(f, SCMP_ACT_ALLOW, SCMP_SYS(write), 0);
    seccomp_rule_add(f, SCMP_ACT_ALLOW, SCMP_SYS(exit_group), 0);
    say("필터 적용 전: "); say(open("/etc/hostname", O_RDONLY) >= 0 ? "파일을 열었다\n" : "열지 못했다\n");
    if (seccomp_load(f)) return 1;
    say("필터 적용 후: "); say(open("/etc/hostname", O_RDONLY) >= 0 ? "파일을 열었다\n" : "열지 못했다 (EPERM)\n");
    _exit(0);
}
