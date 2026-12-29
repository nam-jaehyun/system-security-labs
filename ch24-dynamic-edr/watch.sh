#!/bin/bash
# 컨테이너를 초기화하고 프로그램 하나를 실행한다. 밖에서 관찰한 원본은 logs/이름.raw, 필터링한 기록은 logs/이름.log에 남긴다. usage: sudo ./watch.sh 이름 [초]
cd "$(dirname "$0")"; n=$1; mkdir -p logs; docker compose restart -t 0 box 2>/dev/null; sleep 1; id=$(docker compose ps -q box); cg=$(stat -c %i /sys/fs/cgroup/system.slice/docker-$id.scope)
bpftrace sensor.bt "$cg" > logs/$n.raw 2>logs/$n.err & s=$!
until grep -q ready logs/$n.raw; do sleep 0.2; kill -0 $s 2>/dev/null || { cat logs/$n.err; exit 1; }; done
docker compose exec -T box /opt/apps/$n > /dev/null; sleep "${2:-3}"; kill -INT $s; wait $s
raw=$(grep -c '|' logs/$n.raw); grep -vE -f noise.txt logs/$n.raw | grep '|.*|' > logs/$n.log; rm -f logs/$n.err; echo "$n: $raw events, $(wc -l < logs/$n.log) after noise.txt"
