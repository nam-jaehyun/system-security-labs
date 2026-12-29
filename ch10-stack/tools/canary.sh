#!/bin/bash
# label 함수에서 strcpy를 호출하는 명령어와 카나리를 읽고 비교하는 명령어만 찾는다
for p in price-none price-canary; do echo "$p:"; objdump -d -M intel --no-show-raw-insn /build/$p | sed -n '/<label>:/,/ret/p' | grep -E 'fs:0x28|chk_fail|call.*strcpy' | sed -E 's/^ +/  /; s/\t/ /g; s/  +/  /g'; done
