FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends qemu-system-x86 python3 python3-cryptography gcc libc6-dev >/dev/null && rm -rf /var/lib/apt/lists/*
RUN useradd -u 10001 vmrun
WORKDIR /lab
