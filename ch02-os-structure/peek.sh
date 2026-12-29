#!/bin/bash
# 같은 셸이 실행한 형제 프로세스를 strace로 추적한다. 사용자가 같아도 Yama가 막는지 본다. usage: ./peek.sh
sleep 30 & p=$!
echo "me: uid=$(id -u)   target: sleep, uid=$(stat -c %u /proc/$p)"
echo "ptrace_scope=$(cat /proc/sys/kernel/yama/ptrace_scope)"
echo "- by a sibling:"; timeout 2 strace -p $p 2>&1 | head -1
echo "- as root:"; sudo timeout 1 strace -p $p 2>&1 | head -1
kill $p
