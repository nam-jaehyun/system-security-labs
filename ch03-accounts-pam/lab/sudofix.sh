# 고친 규칙의 문법을 확인한 뒤 적용한다. 실제 서버에서는 스크립트를 옮기기 전에 내용도 검토한다
cat > /tmp/market.new <<'X'
manager  ALL=(root) /usr/bin/systemctl restart shop
packer   ALL=(root) sudoedit /etc/shipping.conf
%shipping ALL=(root) NOPASSWD: /usr/local/bin/label ""
report   ALL=(root) NOPASSWD: /usr/local/sbin/report.sh
X
visudo -cf /tmp/market.new && install -m 440 /tmp/market.new /etc/sudoers.d/market
install -m 755 -o root -g root /srv/deploy/report.sh /usr/local/sbin/report.sh
for u in olddev report; do printf '%-8s' $u; sudo -l -U $u 2>/dev/null | tail -1 | sed 's/^ *//'; done
