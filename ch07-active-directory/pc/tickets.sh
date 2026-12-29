#!/bin/bash
# 받은 티켓을 "서비스, 티켓의 암호 방식"으로 줄여서 보여 준다(전체 출력은 klist -e)
klist -e | awk '/^[0-9]/ {split($5, a, "@"); s = a[1]} /Etype/ {printf "%-45s %s\n", s, $NF}'
