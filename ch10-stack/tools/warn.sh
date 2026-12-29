#!/bin/bash
# usage: warn.sh [파일]   컴파일러 경고를 줄 번호, 경고 이름, 내용의 순서로 줄여 보여 주고 끝에 개수를 적는다
# 경고의 원문은 gcc -O2 -Wall -Wextra -U_FORTIFY_SOURCE -c -o /dev/null /src/warn.c 로 볼 수 있다
o=$(gcc -O2 -Wall -Wextra -U_FORTIFY_SOURCE -c -o /dev/null "/src/${1:-warn.c}" 2>&1) || { echo "$o"; exit 1; }
grep 'warning:' <<< "$o" | sed -E "s#^/src/([a-z_.]+:[0-9]+):[0-9]+: warning: (.*) \[(-W[a-z-]+)=?\]#\1 \3\n    \2#; s/‘|’/'/g" | sed -E 's/^(.{84}).+/\1 …/'
echo "$(grep -c 'warning:' <<< "$o") warnings"
