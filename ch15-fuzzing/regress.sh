#!/bin/bash
# 저장해 둔 입력을 하나씩 넣어 크래시가 나는지 확인한다. usage: regress.sh 프로그램
bad=0; for f in seeds/*.cpn tests/*; do [ -f "$f" ] || continue; if $1 "$f" >/dev/null 2>&1; then echo "ok   $f"; else echo "FAIL $f"; bad=$((bad+1)); fi; done; echo "$bad failed"; [ $bad = 0 ]
