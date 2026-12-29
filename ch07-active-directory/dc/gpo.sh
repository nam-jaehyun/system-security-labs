#!/bin/bash
# GPO 하나를 만들어 PC 조직 단위에 연결한다. 정책: 주변 컴퓨터에 이름을 묻는 기능(LLMNR) 끄기
D=DC=corp,DC=market,DC=example,DC=com; H="-H ldap://dc1.corp.market.example.com -U Administrator --password=${ADMIN_PASS:-Lab-Admin-Pass-07}"
I=$(samba-tool gpo create PC-Baseline $H 2>/dev/null | grep -o '{.*}')
samba-tool gpo load "$I" --content=/lab/gpo.json $H > /dev/null 2>&1
samba-tool gpo setlink "OU=PC,$D" "$I" $H > /dev/null 2>&1
echo "이름  PC-Baseline"; echo "GUID  $I"; echo "연결  OU=PC"
samba-tool gpo show "$I" $H 2>/dev/null | grep -E 'keyname|valuename|"data"' | sed 's/^ */값    /'
