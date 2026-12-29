#!/bin/bash
# 컨테이너 안에서 새로 실행된 프로그램을 watch.txt에 기록한다. 감시할 준비가 끝나면 알리고, 감시는 배경에서 계속한다
# usage: sudo ./watch.sh 컨테이너 [초]
id=$(docker inspect -f '{{.Id}}' "$1") || exit 1
g=/sys/fs/cgroup/system.slice/docker-$id.scope; sec=${2:-30}; rm -f watch.txt
setsid timeout --signal INT "$sec" bpftrace -q -B line -e '
interval:ms:500 /!@on/ { @on = 1; printf("감시 시작\n"); }
tracepoint:sched:sched_process_exec /cgroup == cgroupid("'$g'")/ {
  printf("%-10s uid=%-6d %s\n", strftime("%H:%M:%S", nsecs), uid, str(args->filename)); }
END { clear(@on); }' > watch.txt 2>&1 < /dev/null &
until grep -q '감시 시작' watch.txt 2>/dev/null; do
  kill -0 $! 2>/dev/null || { cat watch.txt; exit 1; }; sleep 0.2
done
echo "준비 완료: ${sec}초 동안 $1의 실행을 watch.txt에 기록한다"
