#!/bin/bash
# 리눅스 컴퓨터의 부팅 방식, TPM, 디스크 암호화 상태를 읽기만 한다
[ "$(uname)" = Linux ] || { echo '리눅스에서 실행한다'; exit 1; }
[ -d /sys/firmware/efi ] && echo 'boot  UEFI' || echo 'boot  BIOS (Secure Boot를 쓸 수 없다)'
[ -d /sys/firmware/efi ] && command -v mokutil > /dev/null && echo "sb    $(mokutil --sb-state 2>&1 | head -1)"
ls /sys/class/tpm/ 2>/dev/null | grep -q . && echo "tpm   $(cat /sys/class/tpm/tpm0/tpm_version_major 2>/dev/null).0" || echo 'tpm   없음'
lsblk -rno TYPE | grep -q crypt && echo 'luks  LUKS 볼륨이 있다' || echo 'luks  없음'
