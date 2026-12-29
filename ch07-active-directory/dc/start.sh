#!/bin/bash
# 처음 켤 때 도메인을 만들고 계정을 채운 뒤, 도메인 컨트롤러를 띄운다
set -e
if [ ! -f /var/lib/samba/ready ]; then
  rm -f /etc/samba/smb.conf
  samba-tool domain provision --realm=CORP.MARKET.EXAMPLE.COM --domain=MARKET --server-role=dc \
    --dns-backend=SAMBA_INTERNAL --adminpass="${ADMIN_PASS:-Lab-Admin-Pass-07}" --host-ip=172.28.7.10 \
    --option="vfs objects = dfs_samba4 acl_xattr xattr_tdb" >/tmp/provision.log 2>&1 || { cat /tmp/provision.log; exit 1; }
  sed -i '/^\[global\]/a\    log level = 1 auth_audit:3\n    log file = /var/log/samba/ad.log' /etc/samba/smb.conf
  cp /var/lib/samba/private/krb5.conf /etc/krb5.conf
  bash /lab/seed.sh >/tmp/seed.log 2>&1 || { cat /tmp/seed.log; exit 1; }
  touch /var/lib/samba/ready
fi
exec samba -F --no-process-group
