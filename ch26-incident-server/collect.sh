#!/bin/bash
# 사라지기 쉬운 것부터 case 폴더로 수집하고, 파일을 하나 저장할 때마다 해시를 적는다. 서버에는 아무것도 설치하거나 쓰지 않는다. usage: ./collect.sh
set -e; cd "$(dirname "$0")"; on() { docker compose exec -T "$@"; }; keep() { cat > "$1"; sha256sum "$1" >> evidence.txt; }
if [ -e case ] || [ -e evidence.txt ]; then echo "case or evidence.txt already exists. rename both first"; exit 1; fi    # 먼저 수집한 증거를 덮어쓰지 않는다
mkdir case
on shop-1 ps -eo pid,ppid,user,args | grep -vE ' ps -eo' | keep case/1-processes.txt
on shop-1 sh -c 'for p in /proc/[0-9]*; do echo "${p#/proc/} $(readlink $p/exe)"; done' | grep ' /' | sort -n | keep case/2-programs.txt
on shop-1 tar -cf - -C / srv/market etc/cron.d etc/systemd/system etc/sudoers.d usr/local/bin usr/local/lib/.cache home/deploy var/backups var/log/nginx var/log/auth.log 2>/dev/null | keep case/3-files.tar
docker compose cp log-1:/outside case/outside 2>/dev/null; sha256sum case/outside/* >> evidence.txt
chmod -R a-w case/*.* case/outside/*; echo "$(wc -l < evidence.txt) files, $(du -sh case | cut -f1)"
