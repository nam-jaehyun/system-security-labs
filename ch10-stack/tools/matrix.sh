#!/bin/bash
# 이름의 길이를 바꿔 가며 어느 보호 기법이 탐지하는지 비교한다
printf '%-15s%-14s%-18s%s\n' build '4 chars' '9 chars' '64 chars'
for p in price-none price-canary price-fortify price-asan price-new; do
  printf '%-15s' $p
  for n in gyul mandarins "$(printf 'n%.0s' {1..64})"; do
    { o=$("/build/$p" "$n" 2>&1); } 2>/dev/null; c=$?
    case $c in 0) [[ $o == *12000* ]] && r='ok' || r='WRONG PRICE';; 139) r='crash';; 134) r='stopped';; 1) r='reported';; 2) r='rejected';; esac
    case $n in gyul) printf '%-14s' "$r";; mandarins) printf '%-18s' "$r";; *) echo "$r";; esac
  done
done
