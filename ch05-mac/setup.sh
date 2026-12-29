#!/bin/bash
# 실습용 프로그램과 데이터를 설치하고 지운다. usage: sudo ./setup.sh up|down|state
case $1 in
up) install -m 755 market-report /usr/local/bin/market-report; mkdir -p /srv/market/out; printf 'tangerine,12900\ncabbage,4500\nradish,2100\n' > /srv/market/orders.csv; echo "installed";;
down) apparmor_parser -R profile-2 2>/dev/null; rm -rf /usr/local/bin/market-report /srv/market; echo "removed";;
state) printf 'profile loaded: %s   program: %s   data: %s\n' "$(grep -c '^market-report ' /sys/kernel/security/apparmor/profiles)" "$(ls /usr/local/bin/market-report 2>/dev/null || echo none)" "$(ls -d /srv/market 2>/dev/null || echo none)";;
esac
