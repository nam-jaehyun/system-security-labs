#!/bin/bash
# 메모리 한도가 있는 컨테이너에서 메모리를 늘려 본다. 종료된 이유는 cgroup의 기록에서 읽는다
docker run --rm --memory 64m --memory-swap 64m --network none python:3.13-alpine sh -c '
python -c "
b = []
for i in range(1, 21):
    b.append(bytearray(10 * 1024 * 1024)); print(i * 10, \"MiB\", flush=True)" > /tmp/out
echo "exit=$?"; tail -1 /tmp/out
echo "memory.max $(cat /sys/fs/cgroup/memory.max)"; grep oom_kill /sys/fs/cgroup/memory.events'
