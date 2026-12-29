# 하늘마켓 사무실 서버의 계정을 만든다(컨테이너 안에서만). 비밀번호는 실습용이다
userdel -r ubuntu 2>/dev/null; groupadd shipping; groupadd deploy
useradd -m -s /bin/bash -c 'store manager' -G shipping,deploy manager
useradd -m -s /bin/bash -c 'packing staff' -G shipping packer
useradd -m -s /bin/bash -c 'former developer' -G shipping,deploy olddev
useradd -m -s /bin/bash -c 'summer part-timer' -G shipping parttime
useradd -r -s /usr/sbin/nologin -c 'nightly report' report
printf 'manager:Tangerine-crate-42\npacker:Tangerine-crate-42\nolddev:Winter-parsley-17\nparttime:Summer-radish-08\n' | chpasswd
su olddev -c 'echo "# old deploy note" > ~/deploy.txt'
install -d -o olddev -g deploy -m 2775 /srv/deploy; su olddev -c 'echo draft > /srv/deploy/notes.txt'
install -m 644 /setup/pam-market /etc/pam.d/market
printf 'deny = 3\nunlock_time = 600\nfail_interval = 900\n' > /etc/security/faillock.conf
printf 'minlen = 15\nusercheck = 1\ndictcheck = 1\n' > /etc/security/pwquality.conf
cat > /etc/sudoers.d/market <<'X'
manager  ALL=(root) /usr/bin/systemctl restart shop
packer   ALL=(root) NOPASSWD: /usr/bin/vim /etc/shipping.conf
olddev   ALL=(ALL:ALL) NOPASSWD: ALL
%shipping ALL=(root) NOPASSWD: /usr/local/bin/label *
report   ALL=(root) NOPASSWD: /srv/deploy/report.sh
X
chmod 440 /etc/sudoers.d/market
printf '#!/bin/sh\necho report\n' > /srv/deploy/report.sh; chmod 775 /srv/deploy/report.sh; chgrp deploy /srv/deploy/report.sh
printf '#!/bin/sh\necho label "$1"\n' > /usr/local/bin/label; chmod 755 /usr/local/bin/label
