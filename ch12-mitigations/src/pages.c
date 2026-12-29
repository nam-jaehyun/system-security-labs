/* 권한이 없는 페이지에 접근하면 어떻게 되는지 확인한다. 멈춘 원인만 출력하고 끝낸다 */
#define _GNU_SOURCE
#include <errno.h>
#include <signal.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/prctl.h>
#include <unistd.h>
#ifndef PR_SET_MDWE
#define PR_SET_MDWE 65
#define PR_MDWE_REFUSE_EXEC_GAIN 1
#endif
static char memo[64];                       /* 데이터: rw- */
static void on_segv(int n, siginfo_t *i, void *u) {
    const char *t = i->si_code == SEGV_ACCERR ? "  -> SIGSEGV: 페이지는 있지만 접근 권한이 없다\n" : "  -> SIGSEGV: 매핑되지 않은 주소다\n";
    if (write(1, t, strlen(t))) _exit(1); _exit(1);
}
static int make_exec(void) {                /* 쓰기 가능한 페이지에 실행 권한을 요청한다 */
    void *p = mmap(0, 4096, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    return mprotect(p, 4096, PROT_READ | PROT_EXEC);
}
static void report(const char *when) {
    if (make_exec() == 0) printf("%s: 허용\n", when); else printf("%s: 거부 (%s)\n", when, strerrorname_np(errno));
}
int main(int c, char **v) {
    struct sigaction s = {.sa_sigaction = on_segv, .sa_flags = SA_SIGINFO}; sigaction(SIGSEGV, &s, 0);
    setvbuf(stdout, 0, _IONBF, 0);
    if (c < 2) return 2;
    if (!strcmp(v[1], "maps")) {
        char l[256]; FILE *f = fopen("/proc/self/maps", "r");
        while (fgets(l, sizeof l, f)) if (strstr(l, "pages") || strstr(l, "[heap]") || strstr(l, "[stack]")) fputs(l, stdout);
    } else if (!strcmp(v[1], "write-code")) { puts("코드가 있는 페이지에 쓰기를 시도한다"); *(volatile char *)main = 0;
    } else if (!strcmp(v[1], "run-data")) { puts("데이터가 있는 페이지를 실행하려고 시도한다"); ((void (*)(void))memo)();
    } else if (!strcmp(v[1], "change")) {
        report("MDWE를 켜기 전");
        if (prctl(PR_SET_MDWE, PR_MDWE_REFUSE_EXEC_GAIN, 0, 0, 0)) { perror("PR_SET_MDWE"); return 1; }
        report("MDWE를 켠 뒤");
    }
    return 0;
}
