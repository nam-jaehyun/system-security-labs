#!/bin/bash
# 새로 만든 서버의 파일을 기준선과 비교한다. usage: ./verify.sh
cd "$(dirname "$0")"; docker compose exec -T shop-new sh -c 'find /srv/market /etc/cron.d /etc/systemd/system /etc/sudoers.d /usr/local /home/deploy /var/backups -type f | sort | xargs sha256sum' > new.txt
sort -k2 case/outside/baseline.txt > base.txt; diff <(awk '{print $2, $1}' base.txt | sort) <(awk '{print $2, $1}' new.txt | sort) | grep '^[<>]' | awk '{print ($1 == "<" ? "before " : "now    ") $2, substr($3, 1, 12)}'
echo "same $(comm -12 <(sort base.txt) <(sort new.txt) | wc -l) files"; rm -f base.txt new.txt
