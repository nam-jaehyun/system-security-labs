#!/bin/bash
# PCR 값을 앞 16자리만 보여 준다(전체는 tpm2_pcrread sha256:0,4,8,9)
tpm2_pcrread sha256:0,4,8,9 | awk '/0x/ {v = tolower(substr($3, 3, 16)); print "PCR " $1, v "…"}'
