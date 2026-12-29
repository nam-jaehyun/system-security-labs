#!/bin/bash
# 연습용 서비스를 /run에만 둔다(재부팅하면 사라진다). usage: sudo ./service.sh up | add 파일 | drop 파일 | score | down
U=/run/systemd/system; D=$U/receipt.service.d; cd "$(dirname "$0")"
go() { systemctl daemon-reload; systemctl restart receipt; for i in 1 2 3 4 5 6 7 8 9 10; do curl -s -o /dev/null 127.0.0.1:8016/ && break; sleep 0.3; done; }
case $1 in
up)    mkdir -p /opt/receipt $D; cp app/receipt.py /opt/receipt/; cp unit/receipt.service $U/; chmod 600 app/secret.key; go; echo "receipt: $(systemctl is-active receipt)";;
add)   cp unit/$2.conf $D/; go; echo "$2: $(systemctl is-active receipt)";;
drop)  rm -f $D/$2.conf; systemctl reset-failed receipt 2>/dev/null; go; echo "receipt: $(systemctl is-active receipt)";;
score) systemd-analyze security receipt --no-pager | tail -1 | awk '{print "exposure", $(NF-2), $(NF-1)}';;
down)  systemctl stop receipt 2>/dev/null; systemctl reset-failed receipt 2>/dev/null; rm -rf $D $U/receipt.service /opt/receipt /var/tmp/receipt /var/lib/receipt /var/lib/private/receipt; systemctl daemon-reload; echo '모두 지웠다';;
esac
