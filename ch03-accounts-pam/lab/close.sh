# 퇴사자의 계정을 비활성화한다: 비밀번호 잠금, 계정 만료, 셸을 nologin으로 변경. 이어서 소유자를 바꿔야 할 파일을 보여 준다. usage: close.sh 이름
usermod --lock --expiredate 1 --shell /usr/sbin/nologin "$1"; passwd -S "$1" | cut -d' ' -f1-2
find /home /srv /var/spool -xdev -user "$1" -type f ! -name '.*' -printf '%p\n' | sort
