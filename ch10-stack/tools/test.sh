#!/bin/bash
# 경계의 앞뒤 길이를 모두 입력한다. Sanitizer를 켜고 빌드한 프로그램이라 오버플로가 생기면 FAIL이 된다
bad=0
for n in 0 1 6 7 8 9 64 5000; do
  s=$(head -c $n /dev/zero | tr '\0' n); o=$(price-new "$s" 2>&1); c=$?
  [ $n -le 7 ] && want=0 || want=2
  [ $c = $want ] && r=ok || { r=FAIL; bad=1; }
  printf 'len %-5s exit %s  %s\n' $n $c $r
done; exit $bad
