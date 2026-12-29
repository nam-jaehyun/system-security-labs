#!/bin/bash
# 컨테이너 안에서 실습 프로그램을 실행한다. usage: ./run.sh 이름 [값 …]
n=$1; shift; f=$(ls lab/$n.* 2>/dev/null) || { ls lab; exit 1; }
case $f in *.py) i=python3;; *) i=bash;; esac
docker compose exec -T files $i /$f "$@"
