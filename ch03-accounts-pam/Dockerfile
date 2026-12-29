FROM ubuntu:24.04
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends sudo pamtester libpam-pwquality libpwquality-tools cracklib-runtime wamerican python3 >/dev/null 2>&1 && update-cracklib >/dev/null && rm -rf /var/lib/apt/lists/*
COPY setup.sh pam-market /setup/
RUN bash /setup/setup.sh
