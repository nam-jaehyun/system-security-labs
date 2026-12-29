#!/bin/bash
# 파일마다 어느 패키지가 설치했는지 확인한다. usage: ./owner.sh 파일…  또는  ./owner.sh < 목록
own() { p=$(dpkg -S "$1" 2>/dev/null || dpkg -S "/usr$1" 2>/dev/null || dpkg -S "${1#/usr}" 2>/dev/null); echo "$1  ${p%%:*}" | awk 'NF == 1 {$2 = "(패키지 없음)"} {printf "%-48s %s\n", $1, $2 " " $3}'; }
if [ $# -gt 0 ]; then for f in "$@"; do own "$f"; done; else while read -r f; do own "$f"; done; fi
