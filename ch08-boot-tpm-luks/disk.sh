#!/bin/bash
# usage: sudo ./disk.sh 명령   파일 하나를 디스크처럼 쓴다(work/disk.img, 64MiB)
#   make 만들기   tpm TPM의 키로 열기   recovery 복구 키로 열기   close 닫기   break 헤더 지우기   restore 헤더 복구
K='--pbkdf-memory 262144'      # 비밀번호에서 키를 유도할 때 쓰는 메모리(256MiB). 실습 VM이 작아 기본값보다 줄였다
cd "$(dirname "$0")" || exit 1; I=work/disk.img; N=ch08-orders; M=/mnt/ch08-orders
show() { mkdir -p $M; mount /dev/mapper/$N $M && cat $M/orders.txt; }
case $1 in
make)
  [ -f work/disk.key ] || { echo '먼저 seal.sh로 키를 봉인한다'; exit 1; }
  python3 -c "import secrets; print('-'.join(f'{secrets.randbelow(10**6):06d}' for _ in range(8)), end='')" > recovery.txt
  chmod 600 recovery.txt; rm -f $I header.bak; truncate -s 64M $I
  cryptsetup luksFormat $K --batch-mode --type luks2 --key-file recovery.txt $I && echo '키 슬롯 0: 복구 키 (recovery.txt)'
  cryptsetup luksAddKey $K --batch-mode --key-file recovery.txt $I work/disk.key && echo '키 슬롯 1: TPM에 봉인한 키'
  shred -u work/disk.key && echo '봉인하지 않은 키 파일을 지웠다'
  cryptsetup open --key-file recovery.txt $I $N && mkfs.ext4 -q /dev/mapper/$N && mkdir -p $M && mount /dev/mapper/$N $M
  echo 'order 1001 hana 32000' > $M/orders.txt; umount $M; cryptsetup close $N
  cryptsetup luksHeaderBackup $I --header-backup-file header.bak && echo '헤더를 header.bak에 백업했다';;
tpm)
  k=$(set -o pipefail; docker compose exec -T pc unseal.sh < /dev/null | base64 -w0) || { echo '키를 받지 못해 열지 못했다'; exit 1; }
  printf %s "$k" | base64 -d | cryptsetup open --key-file - $I $N && show;;
recovery) cryptsetup open --key-file recovery.txt $I $N && show;;
close) umount $M && cryptsetup close $N && rmdir $M && echo '닫았다';;
break) dd if=/dev/zero of=$I bs=1M count=16 conv=notrunc status=none && echo '앞 16MiB를 0으로 덮었다';;
restore) cryptsetup luksHeaderRestore --batch-mode $I --header-backup-file header.bak && echo '헤더를 복구했다';;
*) sed -n 2,3p "$0";;
esac
