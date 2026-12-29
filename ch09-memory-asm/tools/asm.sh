#!/bin/bash
# usage: asm.sh 프로그램 함수   그 함수의 어셈블리만 보여 준다(주소는 끝 네 자리)
objdump -d --no-show-raw-insn -M intel "/build/$1" | awk -v f="<$2>:" '$2 == f {on = 1; next} /^$/ {on = 0} on' | sed -E 's/^ +([0-9a-f]+):\t/\1  /; s/ +#.*//; s/ +$//'
