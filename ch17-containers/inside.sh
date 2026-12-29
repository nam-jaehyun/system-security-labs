#!/bin/sh
# 컨테이너 안에서 본 자신의 권한
echo "uid        $(id -u)"
grep -E 'CapEff|NoNewPrivs|Seccomp:' /proc/self/status
echo "memory.max $(cat /sys/fs/cgroup/memory.max)"
echo "pids.max   $(cat /sys/fs/cgroup/pids.max)"
touch /app/x 2>&1; touch /tmp/x && echo '/tmp에는 쓸 수 있다'
echo "AppArmor   $(cat /proc/self/attr/current)"
