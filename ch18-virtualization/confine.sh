#!/bin/bash
# 하이퍼바이저 프로세스(QEMU)의 권한을 읽는다. usage: ./confine.sh  (컨테이너 안에서)
Q='qemu-system-x86_64 -machine q35 -nodefaults -S -display none -m 64'
show() {
  "${@:2}" 2>/dev/null & sleep 1; p=$!
  echo "[$1] $(grep -E '^Uid|CapEff|^Seccomp' /proc/$p/status | awk '{printf "%s %s  ", $1, $2}')"
  kill $p; wait $p
}
show old $Q
show new setpriv --reuid=vmrun --regid=vmrun --clear-groups --no-new-privs \
  $Q -sandbox on,obsolete=deny,elevateprivileges=deny,spawn=deny,resourcecontrol=deny
