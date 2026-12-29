# 급히 만든 서버. 보안 설정 기준 여덟 가지를 하나도 지키지 않는다
# SSH 호스트 키는 이미지에서 지우고, 컨테이너를 처음 켤 때 만든다
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends openssh-server python3 python3-apt sudo cron telnet >/dev/null && rm -rf /etc/ssh/ssh_host_* /var/lib/apt/lists/*
RUN useradd -m -s /bin/bash deploy && echo 'deploy ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/deploy && chmod 440 /etc/sudoers.d/deploy \
 && useradd -m -s /bin/bash tmpadmin && mkdir -p /run/sshd /opt/market \
 && printf 'PermitRootLogin yes\nMaxAuthTries 20\n' > /etc/ssh/sshd_config.d/10-quick.conf \
 && echo 'db_host=db.example.com' > /opt/market/app.conf && chmod 666 /opt/market/app.conf \
 && chmod 644 /etc/crontab && ln -sf /dev/null /etc/motd
CMD ["sh", "-c", "ssh-keygen -A; until [ -f /keys/id.pub ]; do sleep 0.2; done; install -d -o deploy -m 700 /home/deploy/.ssh; install -o deploy -m 600 /keys/id.pub /home/deploy/.ssh/authorized_keys; exec /usr/sbin/sshd -D -e"]
