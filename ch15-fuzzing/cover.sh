#!/bin/bash
# 폴더에 든 입력이 coupon_fixed.c의 코드 영역을 얼마나 실행했는지 측정한다. usage: cover.sh 폴더
export LLVM_PROFILE_FILE=/tmp/c.profraw; bin/cov-new -runs=0 "$1" >/dev/null 2>&1
llvm-profdata merge -o /tmp/c.prof /tmp/c.profraw
llvm-cov report bin/cov-new -instr-profile=/tmp/c.prof src/coupon_fixed.c 2>/dev/null | awk '/coupon_fixed/ {print "regions " $2 ", missed " $3 ", covered " $4}'
