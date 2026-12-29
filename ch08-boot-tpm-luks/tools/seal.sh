#!/bin/bash
# 무작위 키 32바이트를 만들어 TPM에 봉인한다. 현재의 PCR 0, 4, 8, 9와 같을 때만 꺼낼 수 있다
set -e; cd /work; Q='tpm2_flushcontext -t'
tpm2_createpolicy --policy-pcr -l sha256:0,4,8,9 -L pcr.policy > /dev/null
tpm2_createprimary -C o -c primary.ctx > /dev/null 2>&1; $Q
head -c 32 /dev/urandom > disk.key                         # 디스크를 등록할 때까지만 잠깐 둔다
tpm2_create -C primary.ctx -L pcr.policy -i disk.key -u sealed.pub -r sealed.priv > /dev/null 2>&1; $Q
rm -f primary.ctx
echo "봉인함: sealed.pub $(stat -c %s sealed.pub)바이트, sealed.priv $(stat -c %s sealed.priv)바이트 (PCR 0,4,8,9)"
