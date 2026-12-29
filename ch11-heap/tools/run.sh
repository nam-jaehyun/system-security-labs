#!/bin/bash
# usage: run.sh 프로그램   실행하고 종료 코드와 뜻을 덧붙인다. Sanitizer 보고서는 실습 소스가 나오는 줄만 줄여서 출력한다
{ "/build/$1" > /tmp/out 2>&1; } 2> /dev/null; c=$?
grep -E '(ERROR|READ|WRITE).*|^freed by|^previously|^allocated by|^Direct|is located|/src/|screen|-gyul|written|failed|^first|^free\(\)' /tmp/out | grep -vE 'libsanitizer|SUMMARY' |
  sed -E 's/^==[0-9]+==//; s/ (on|at) (unknown )?address 0x.*//; s/ on 0x[0-9a-f]+.*//; s/^0x[0-9a-f]+ is located/  place:/; s/ \[0x.*//; s/ at 0x.*//; s/ +#[0-9]+ 0x[0-9a-f]+ in ([a-z_]+) (\/src.*)/    \1  \2/; s/ by thread T0.*/ at/' | head -${2:-14}
case $c in 0) w=normal;; 1) w='reported by Sanitizer';; 134) w='SIGABRT, stopped itself';; 139) w='SIGSEGV, stopped by kernel';; *) w=;; esac
echo "exit $c  $w"
