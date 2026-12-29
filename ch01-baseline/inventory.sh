#!/bin/bash
# 서버의 현재 상태를 조사해 항목마다 파일 하나로 저장한다. usage: sudo ./inventory.sh now
d=${1:?저장할 폴더 이름}; mkdir -p "$d"; export LC_ALL=C
getent passwd | awk -F: '$7 !~ /(nologin|false|sync)$/ {print $1, "uid=" $3, $7}' | sort > "$d/login-users"
getent group sudo adm docker | awk -F: '$4 {print $1 ": " $4}' | sort > "$d/strong-groups"
ss -H -tulnp | awk '{split($0, p, "\""); n = split($5, a, ":"); if ($5 !~ /^(127\.|\[::1\])/) print $1, a[n], p[2]}' | sort -u > "$d/open-ports"
# packagekit은 apt를 쓸 때 잠깐 실행됐다가 스스로 꺼지므로 뺀다
systemctl list-units --type=service --state=running --no-legend --plain | awk '$1 !~ /^(user@|packagekit)/ {print $1}' | sort > "$d/services"
find / -xdev \( -path /proc -o -path /var/lib/docker -o -path /var/lib/containerd \) -prune -o -type f -perm -4000 -printf '%p\n' 2>/dev/null | sort > "$d/setuid-files"
find /etc/cron* /etc/systemd/system /var/spool/cron -type f 2>/dev/null | sort > "$d/scheduled"
find /usr/local/bin /usr/local/sbin /opt -type f 2>/dev/null | sort > "$d/hand-made"
[ -n "$SUDO_USER" ] && chown -R "$SUDO_USER:" "$d"
wc -l "$d"/* | awk '$2 != "total" {sub(/.*\//, "", $2); printf "%4d  %s\n", $1, $2}'
