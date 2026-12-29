#!/bin/bash
# 프로그램마다 두 번 컴파일한다: 일반 빌드(이름)와 AddressSanitizer 빌드(이름-asan)
cd /build
for p in chunks cart cart_new twice short grow leak; do
  gcc -O0 -g -w -o $p /src/$p.c; gcc -O0 -g -w -fsanitize=address -fno-omit-frame-pointer -o $p-asan /src/$p.c
done
[ "$1" = wait ] && exec sleep infinity; true
