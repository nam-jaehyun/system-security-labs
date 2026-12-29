#!/bin/bash
# 커널의 보안 설정을 읽기만 한다. usage: ./knobs.sh
ck() { v=$(cat "/proc/sys/${1//.//}" 2>/dev/null || echo '?'); [ "$v" != '?' ] && [ "$v" -ge "$2" ] && m=ok || m=check; printf '%-40s %-4s want>=%s  %s\n' "$1" "$v" "$2" "$m"; }
ck kernel.kptr_restrict 1
ck kernel.dmesg_restrict 1
ck kernel.unprivileged_bpf_disabled 1
ck kernel.yama.ptrace_scope 1
ck kernel.randomize_va_space 2
ck kernel.perf_event_paranoid 2
ck fs.protected_symlinks 1
echo "loaded modules: $(($(lsmod | wc -l) - 1))   tainted: $(cat /proc/sys/kernel/tainted)"
