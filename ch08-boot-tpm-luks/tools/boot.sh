#!/bin/bash
# usage: boot.sh [good|changed]   구성 요소를 차례로 측정해 PCR을 확장하며 부팅을 재현한다
# changed는 커널 명령줄만 다르다. 실제 부팅에서도 PCR마다 측정 대상이 정해져 있다
power.sh > /dev/null
P=/parts; [ "$1" = changed ] && C=$P/cmdline.changed || C=$P/cmdline
while read -r pcr file what; do
  h=$(sha256sum < "$file" | cut -d' ' -f1); tpm2_pcrextend "$pcr:sha256=$h"
  printf 'PCR %-2s <- %s…  %s\n' "$pcr" "${h:0:16}" "$what"
done <<X
0 $P/firmware firmware
4 $P/loader bootloader
8 $C cmdline
9 $P/kernel kernel
9 $P/initrd initrd
X
