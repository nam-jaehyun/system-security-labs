#!/bin/bash
# 봉인한 키를 꺼내 표준 출력으로 내보낸다. PCR이 다르면 TPM이 거절한다
cd /work; T=$(mktemp -d); trap 'rm -rf $T' EXIT
tpm2_createprimary -C o -c $T/p.ctx > /dev/null 2>&1; tpm2_flushcontext -t
tpm2_load -C $T/p.ctx -u sealed.pub -r sealed.priv -c $T/s.ctx > /dev/null 2>&1 || { echo '봉인한 파일을 불러오지 못했다: 이 TPM이 봉인한 파일이 아니다' >&2; exit 1; }
tpm2_flushcontext -t; tpm2_unseal -c $T/s.ctx -p pcr:sha256:0,4,8,9 2> $T/err || {
  r=$(grep -o 'a policy check failed' $T/err | head -1); echo "TPM이 거절했다: ${r:-$(tail -1 $T/err)}" >&2; exit 1; }
