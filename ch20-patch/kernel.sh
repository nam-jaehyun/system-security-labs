#!/bin/bash
# 실행 중인 커널을 설치된 커널, 두 취약점의 수정 버전과 비교하고 Livepatch의 상태를 본다(읽기만 한다)
echo "running    $(uname -r)"
echo "installed  $(ls /boot/vmlinuz-[0-9]* | sed 's/.*vmlinuz-//' | sort -V | tail -1)"
echo "livepatch  $(ls /sys/kernel/livepatch 2>/dev/null | wc -l)"
# 수정 버전은 커널 계열마다 다르다. 아래 두 값은 Ubuntu 24.04의 기본(generic 6.8) 커널에만 맞는다
[[ $(uname -r) == 6.8.0-*-generic ]] || { echo "6.8 generic 커널이 아니다. ubuntu.com/security에서 이 계열의 수정 버전을 찾는다"; exit 0; }
r=$(sed -E 's/^Ubuntu ([^ ]+)-generic.*/\1/' /proc/version_signature)
for f in 6.8.0-58.60 6.8.0-87.88; do dpkg --compare-versions "$r" ge $f && echo "$r >= $f  fixed" || echo "$r <  $f  not fixed"; done
