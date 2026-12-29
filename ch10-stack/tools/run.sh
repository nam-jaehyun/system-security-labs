#!/bin/bash
# usage: run.sh 프로그램 [이름]   실행하고 종료 코드와 뜻을 덧붙인다. 이름 대신 @64라고 쓰면 n을 64개 입력한다
p=$1; a=$2; [[ $a == @* ]] && a=$(printf 'n%.0s' $(seq "${a#@}"))
{ "/build/$p" ${a:+"$a"} > /tmp/out 2>&1; } 2> /dev/null; c=$?
# Sanitizer의 보고는 앞부분만, 주소와 라이브러리의 긴 이름은 줄여서 보여 준다
grep -E '^(name too|ERROR|==|READ|WRITE|\*\*\*|/src|[a-z]+: |[0-9]+$)|/src/' /tmp/out | grep -vE '^=+$|load of address' | sed -E 's/^==[0-9]+==//; s/ (on|at) (address )?0x.*//; s/ in ([a-z_]+) .*(\/src.*)/ in \1  \2/; s/0x[0-9a-f]+ in/in/; s/n{20,}/nnnn…/' | awk '/#0/ && n++ {next} 1' | head -5
case $c in 0) w=normal;; 1) w='stopped by Sanitizer';; 2) w='rejected by program';; 134) w='SIGABRT, stopped itself';; 139) w='SIGSEGV, stopped by kernel';; *) w=;; esac
echo "exit $c  $w"
