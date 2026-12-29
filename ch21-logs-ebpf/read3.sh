#!/bin/bash
# 같은 파일을 세 가지 방법으로 읽는다: 일반 권한, sudo, 심볼릭 링크
f=$1
cat "$f" > /dev/null
sudo head -1 "$f" > /dev/null
ln -sf "$f" /tmp/report.csv; tail -1 /tmp/report.csv > /dev/null; rm /tmp/report.csv
echo '세 번 읽었다'
