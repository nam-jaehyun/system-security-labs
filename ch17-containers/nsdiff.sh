#!/bin/bash
# 호스트의 셸과 컨테이너의 네임스페이스 번호를 비교한다. usage: sudo ./nsdiff.sh 컨테이너
p=$(docker inspect -f '{{.State.Pid}}' "$1") || exit 1
printf '%-8s %-14s %-14s %s\n' kind host container ''
for k in mnt pid net uts ipc cgroup user time; do
  a=$(readlink /proc/$$/ns/$k | tr -dc 0-9); b=$(readlink /proc/$p/ns/$k | tr -dc 0-9)
  [ "$a" = "$b" ] && m=same || m=different
  printf '%-8s %-14s %-14s %s\n' $k "$a" "$b" $m
done
