#!/bin/bash
# 컴파일 경고를 모은다. -fanalyzer는 함수 호출을 따라가며 실행 경로를 분석한다
for p in cart twice short grow leak; do
  w=$(gcc -O2 -g -Wall -Wextra -fanalyzer -c -o /dev/null /src/$p.c 2>&1 | grep 'warning:' | grep -oE '[0-9]+:[0-9]+: warning|\[-W[a-z-]+' | sed -E 's/:.*//; s/\[//' | paste -d' ' - - | sort -u | awk '{printf "%sline %s %s", (NR > 1 ? ", " : ""), $1, $2}')
  printf '%-9s %s\n' $p "${w:--}"
done
