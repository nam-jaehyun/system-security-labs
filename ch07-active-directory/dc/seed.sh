#!/bin/bash
# 하늘마켓의 조직과 계정. 실제 회사에서 흔히 보는 설정 실수를 일부러 넣었다
set -e
D=DC=corp,DC=market,DC=example,DC=com
samba-tool domain passwordsettings set --min-pwd-length=7 --account-lockout-threshold=0
for o in Staff PC Servers Admin; do samba-tool ou create "OU=$o,$D"; done
add() { samba-tool user create "$1" "$2" --userou="OU=$3" --description="$4"; }
add manager     Lab-Manager-07   Staff "매장 운영 직원"
add clerk       Lab-Clerk-07     Staff "상담 직원"
add itops       Lab-Itops-07     Staff "IT 담당 (평소 계정)"
add itops-adm   Lab-ItopsAdm-07  Admin "IT 담당 (관리자 계정)"
add svc-report  Report07         Servers "보고서 서비스, 비밀번호 Report07"
add svc-scan    Lab-Scan-07      Servers "문서 스캐너"
samba-tool group add Helpdesk   --groupou=OU=Staff
samba-tool group add Server-Ops --groupou=OU=Admin
samba-tool group addmembers Helpdesk clerk,itops
samba-tool group addmembers Server-Ops Helpdesk           # 실수: 급할 때 만든 중첩 그룹
samba-tool group addmembers "Domain Admins" Server-Ops,itops-adm,svc-report
samba-tool user setexpiry svc-report --noexpiry
samba-tool spn add HTTP/report.corp.market.example.com svc-report
samba-tool computer create web-01 --computerou=OU=Servers
samba-tool computer create pc-01 --computerou=OU=PC
samba-tool delegation for-any-service 'web-01$' on
flag() { printf 'dn: %s\nchangetype: modify\nreplace: userAccountControl\nuserAccountControl: %s\n' "$1" "$2" | ldbmodify -H /var/lib/samba/private/sam.ldb; }
flag "CN=svc-scan,OU=Servers,$D" $((0x200 | 0x400000))    # 실수: 사전 인증을 끔
