#!/bin/bash
# 급히 만들고 잊기 쉬운 항목 세 가지를 만들고 지운다: 임시 웹 서버, 손으로 만든 프로그램, 예약 작업. usage: sudo ./demo.sh up|down
case $1 in
up) [ -e /etc/cron.d/demo-report ] && { echo '이미 만들어져 있다. 먼저 down을 실행한다'; exit 1; }
    mkdir -p /srv/demo; echo '임시 페이지' > /srv/demo/index.html
    systemd-run --quiet --unit=demo-web --property=DynamicUser=yes --working-directory=/srv/demo python3 -m http.server 8088
    for i in {1..50}; do ss -Hltn 'sport = :8088' | grep -q . && break; sleep 0.2; done   # 포트가 열릴 때까지 기다린다
    printf '#!/bin/sh\ndate >> /tmp/demo.log\n' > /usr/local/bin/demo-report; chmod 755 /usr/local/bin/demo-report
    echo '0 3 * * * nobody /usr/local/bin/demo-report' > /etc/cron.d/demo-report; echo '임시 항목 세 가지를 만들었다';;
down) systemctl stop demo-web 2>/dev/null; rm -rf /srv/demo /usr/local/bin/demo-report /etc/cron.d/demo-report /tmp/demo.log; echo '임시 항목을 모두 지웠다';;
esac
