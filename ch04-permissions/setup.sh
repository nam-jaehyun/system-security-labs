# 하늘마켓 파일 서버의 계정과 디렉터리를 만든다(컨테이너 안에서만)
userdel -r ubuntu 2>/dev/null; groupadd finance; groupadd shipping
useradd -m -G finance manager; useradd -m -G finance duri; useradd -m -G shipping packer; useradd -m auditor; useradd -r -s /usr/sbin/nologin web
install -d -o manager -g finance -m 750 /srv/finance
echo 'sales 12900' > /srv/finance/sales.txt; chown manager:finance /srv/finance/sales.txt; chmod 640 /srv/finance/sales.txt
echo 'odd' > /srv/finance/odd.txt; chown manager:finance /srv/finance/odd.txt; chmod 040 /srv/finance/odd.txt
install -d -o root -g shipping -m 775 /srv/box; install -d -o root -g shipping -m 2775 /srv/label
# 아래는 점검에서 찾을 권한: 급히 넓힌 뒤 되돌리지 않은 것
install -d -m 755 /srv/shop /srv/keys; echo 'db_password=practice-only' > /srv/shop/config.ini; chmod 666 /srv/shop/config.ini
echo '#!/bin/sh' > /srv/shop/nightly.sh; chmod 777 /srv/shop/nightly.sh; install -d -m 777 /srv/upload
echo 'practice key, not real' > /srv/keys/deploy.key; chmod 644 /srv/keys/deploy.key
