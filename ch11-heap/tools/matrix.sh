#!/bin/bash
# 프로그램마다 일반 실행의 결과와 두 도구의 탐지 여부를 비교한다
printf '%-10s%-12s%-12s%s\n' program plain valgrind asan
for p in cart twice short grow leak cart_new; do
  { /build/$p > /dev/null 2>&1; } 2>/dev/null; a=$?; [ $a = 0 ] && a='exit 0' || a=stopped
  valgrind -q --leak-check=full --error-exitcode=9 /build/$p > /dev/null 2>&1; b=$?; [ $b = 0 ] && b=- || b=found
  { /build/$p-asan > /dev/null 2>&1; } 2>/dev/null; c=$?; [ $c = 0 ] && c=- || c=found
  printf '%-10s%-12s%-12s%s\n' "$p" "$a" "$b" "$c"
done
