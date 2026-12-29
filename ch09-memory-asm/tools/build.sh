#!/bin/bash
# 실습 프로그램을 컴파일한다. -O0은 최적화하지 않음, -O2는 최적화, -g는 디버그 정보(줄 번호, 변수 이름) 포함
cd /build; for p in where order layout crash; do gcc -O0 -g -Wall -o $p /src/$p.c; done
gcc -O2 -g -Wall -o order-O2 /src/order.c
gcc -O2 -Wall -Wno-unused-result -o wipe /src/wipe.c; gcc -O2 -Wall -Wno-unused-result -DSAFE -o wipe-safe /src/wipe.c
[ "$1" = wait ] && exec sleep infinity; true
