#!/bin/bash
# 하늘마켓의 키로 부트로더에 서명하고, 펌웨어처럼 네 파일을 확인한다. 부트로더는 우분투 패키지에 든 서명 없는 파일이다
# 실제 dbx의 해시는 서명 부분을 빼고 계산한 Authenticode 해시다. 여기서는 간단히 파일 전체의 SHA-256을 쓴다
set -e; mkdir -p /work/sb; cd /work/sb
if [ ! -f db.key ]; then
  openssl req -x509 -newkey rsa:2048 -nodes -days 3650 -subj '/CN=Haneul Market db/' -keyout db.key -out db.crt 2>/dev/null
  cp /usr/lib/systemd/boot/efi/systemd-bootx64.efi unsigned.efi
  sbsign --key db.key --cert db.crt --output signed.efi unsigned.efi > /dev/null 2>&1
  python3 - <<'P'
b = bytearray(open('signed.efi', 'rb').read()); i = b.index(b'LoaderInfo'.decode().encode('utf-16le')); b[i] ^= 1   # 1바이트를 바꾼다
open('changed.efi', 'wb').write(b)
b = bytearray(open('unsigned.efi', 'rb').read()); i = b.index('LoaderInfo'.encode('utf-16le')); b[i] ^= 2; open('old.tmp', 'wb').write(b)
P
  sbsign --key db.key --cert db.crt --output old.efi old.tmp > /dev/null 2>&1; rm old.tmp      # 서명은 유효하지만 취약점이 발견된 옛 버전이라고 가정한다
  sha256sum old.efi | cut -d' ' -f1 > dbx
fi
for f in signed unsigned changed old; do
  if grep -q "$(sha256sum $f.efi | cut -d' ' -f1)" dbx; then r='거절: dbx에 있다'
  elif sbverify --cert db.crt $f.efi > /dev/null 2>&1; then r='실행: db의 인증서로 확인됨'
  else r='거절: 맞는 서명이 없다'; fi
  printf '%-13s %s\n' $f.efi "$r"
done
