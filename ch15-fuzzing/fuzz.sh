#!/bin/bash
# 퍼저를 실행한다. usage: ./run.sh ./fuzz.sh first|why|small|collect|again
mkdir -p out more corpus tests
case $1 in
first)   # 시드 없이 시작해 첫 크래시에서 멈춘다
  bin/fuzz-old -seed=1 -artifact_prefix=out/ > out/log.txt 2>&1; grep NEW out/log.txt | awk '{print $1, $2, $3, $4, $7, $8}' | tail -5;;
why)     # 보고서에서 크래시의 원인을 알려 주는 줄만 뽑는다
  grep -E 'ERROR|^(WRITE|READ)|#[0-9] .* in (parse|LLVMF)' out/log.txt | sed 's/ at pc .*//';;
small)   # 크래시를 일으킨 입력을 최소화한다
  bin/fuzz-old -minimize_crash=1 -runs=100000 -exact_artifact_path=out/small.cpn out/crash-* > /dev/null 2>&1; ls -l out | awk '/crash|small/ {print $5 " bytes  " substr($9, 1, 16)}';;
collect) # 크래시가 나도 계속 실행하며 40초 동안 모은다
  bin/fuzz-old -fork=1 -ignore_crashes=1 -max_total_time=${2:-40} -artifact_prefix=more/ corpus seeds > out/fork.txt 2>&1; python3 triage.py bin/fuzz-old more;;
again)   # 수정한 파서를 모아 둔 코퍼스에서 이어 퍼징한다
  bin/fuzz-new -seed=1 -max_total_time=60 corpus seeds 2>&1 | grep -E 'INITED|Done' | cut -c1-60;;
esac
