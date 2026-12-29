FROM python:3.13-slim
RUN apt-get update && apt-get install -y --no-install-recommends openssh-client >/dev/null && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir -q ansible-core==2.20.*
ENV ANSIBLE_CONFIG=/site/ansible.cfg PYTHONWARNINGS=ignore
WORKDIR /site
# 실습용 접속 키는 볼륨에 없을 때만 만든다(처음 시작할 때 한 번)
ENTRYPOINT ["sh", "-c", "[ -f /keys/id ] || ssh-keygen -q -t ed25519 -N '' -f /keys/id; exec \"$@\"", "--"]
