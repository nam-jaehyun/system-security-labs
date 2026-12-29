FROM ubuntu:24.04
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    samba samba-ad-dc samba-ad-provision samba-dsdb-modules samba-vfs-modules winbind krb5-user python3-markdown python3-cryptography tdb-tools ldb-tools && rm -rf /var/lib/apt/lists/*
CMD ["/lab/start.sh"]
