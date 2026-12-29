FROM ubuntu:24.04
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    swtpm tpm2-tools libtss2-tcti-swtpm0t64 sbsigntool openssl systemd-boot-efi python3 && rm -rf /var/lib/apt/lists/*
ENV TPM2TOOLS_TCTI=swtpm:host=127.0.0.1,port=2321 PATH=/tools:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
