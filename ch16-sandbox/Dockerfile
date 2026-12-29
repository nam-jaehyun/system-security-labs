FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev linux-libc-dev libseccomp-dev make && rm -rf /var/lib/apt/lists/*
WORKDIR /lab
USER 1000:1000
