#!/bin/bash
# 디렉터리 안의 파일, 상위 경로, 밖을 가리키는 심볼릭 링크를 차례로 연다. usage: inside.sh old|new
rm -rf work; mkdir -p work/box; echo '감귤 사진' > work/box/a.txt; echo '회원 목록' > work/members.txt; ln -s ../members.txt work/box/link.txt
for n in a.txt ../members.txt link.txt; do bin/inside $1 $n; done
