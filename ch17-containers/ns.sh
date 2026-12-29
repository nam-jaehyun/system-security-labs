#!/bin/bash
# 네임스페이스를 직접 만든다. usage: sudo ./ns.sh
unshare --pid --fork --mount-proc --uts --net --ipc bash -c '
hostname room-1
echo "호스트 이름: $(hostname)"
echo "프로세스:"; ps -eo pid,comm --no-headers
echo "네트워크:"; ip -br link'
echo "실제 호스트의 이름: $(hostname), 프로세스: $(ps -e --no-headers | wc -l)개"
