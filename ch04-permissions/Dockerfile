FROM ubuntu:24.04
RUN apt-get update >/dev/null && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends acl libcap2-bin python3 >/dev/null 2>&1 && rm -rf /var/lib/apt/lists/*
COPY setup.sh /setup/
RUN bash /setup/setup.sh
