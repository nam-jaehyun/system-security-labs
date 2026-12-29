FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive
# 연습을 위해 Ubuntu 24.04가 출시될 때의 libssl로 되돌려 둔다
RUN apt-get update && apt-get install -y --no-install-recommends apt-utils python3 python3-pip procps >/dev/null \
 && apt-get install -y --allow-downgrades libssl3t64=3.0.13-0ubuntu3 >/dev/null && pip install -q --break-system-packages cvss==3.6
WORKDIR /lab
