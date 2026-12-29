#!/bin/bash
# 점검에서 나온 것을 고친다. samba-tool로 다섯 줄, 마지막에 ldbmodify로 속성 다섯 가지를 고친다
# svc-report의 비밀번호 만료도 켠다. 실제 서비스라면 만료일 전에 바꿀 담당자를 정하거나 gMSA로 옮긴다
D=DC=corp,DC=market,DC=example,DC=com; T() { echo "+ $*"; samba-tool "$@" > /dev/null 2>/tmp/fix.err || cat /tmp/fix.err; }
T group removemembers Server-Ops Helpdesk
T group removemembers "Domain Admins" Server-Ops,svc-report
T user setpassword svc-report --random-password
T delegation for-any-service 'web-01$' off
T domain passwordsettings set --min-pwd-length=14 --account-lockout-threshold=10
echo '+ ldbmodify: svc-scan 사전 인증, svc-report 만료, 설명, AES, 컴퓨터 가입 0대'
ldbmodify -H /var/lib/samba/private/sam.ldb > /tmp/fix.err <<X || cat /tmp/fix.err
dn: CN=svc-scan,OU=Servers,$D
changetype: modify
replace: userAccountControl
userAccountControl: 512

dn: CN=svc-report,OU=Servers,$D
changetype: modify
replace: description
description: report service
-
replace: userAccountControl
userAccountControl: 512
-
replace: msDS-SupportedEncryptionTypes
msDS-SupportedEncryptionTypes: 24

dn: $D
changetype: modify
replace: ms-DS-MachineAccountQuota
ms-DS-MachineAccountQuota: 0
X
