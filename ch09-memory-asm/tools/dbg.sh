#!/bin/bash
# usage: dbg.sh 프로그램 명령파일   gdb/이름.gdb에 적어 둔 명령을 차례로 실행한다(직접 입력하려면 gdb 프로그램)
gdb -q -batch -x "/gdb/$2.gdb" "/build/$1" 2>&1 | sed -n '/^=====$/,$p' | sed 1d | expand
