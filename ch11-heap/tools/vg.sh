#!/bin/bash
# usage: vg.sh 프로그램   다시 컴파일하지 않고 Valgrind로 실행한다. 첫 번째 오류만 줄여서 출력한다(전체 보고서는 valgrind /build/프로그램)
valgrind --leak-check=full --error-exitcode=9 "/build/$1" > /tmp/v 2>&1; c=$?
sed -E 's/^==[0-9]+== ?//' /tmp/v | grep -E "^ *(Invalid|Address|Block was)|definitely lost in|\((cart|twice|short|grow|leak)\.c" | awk '/Invalid|definitely/ && n++ {exit} 1' | sed -E 's/0x[0-9A-F]+: //; s/Address 0x[0-9a-f]+/Address/; s/ in loss record.*//; s/^ +/  /'
echo "exit $c"
