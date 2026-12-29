#!/bin/bash
# 연습용 컴퓨터의 전원을 껐다 켠다. PCR은 초깃값으로 돌아가고, TPM에 저장된 시드와 키는 그대로 남는다. docker compose down을 하면 TPM도 새로 만들어진다
mkdir -p /var/tpm
if [ -f /var/tpm/pid ]; then kill "$(cat /var/tpm/pid)" 2>/dev/null; rm -f /var/tpm/pid; sleep .5; fi
swtpm socket --tpm2 --tpmstate dir=/var/tpm --server type=tcp,port=2321 --ctrl type=tcp,port=2322 \
  --flags not-need-init,startup-clear --pid file=/var/tpm/pid --daemon
echo '전원을 껐다 켰다'
if [ "$1" = wait ]; then exec sleep infinity; fi
