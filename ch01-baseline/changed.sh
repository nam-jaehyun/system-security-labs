#!/bin/bash
# 두 목록을 비교해 생긴 것(+)과 사라진 것(-)만 보여 준다. usage: ./changed.sh base now
n=0
for f in "$1"/*; do k=$(basename "$f"); while read -r l; do echo "$k  $l"; n=$((n+1)); done < <(diff "$f" "$2/$k" | sed -n 's/^> /+ /p; s/^< /- /p'); done
echo "달라진 항목 $n개"; [ $n = 0 ]
