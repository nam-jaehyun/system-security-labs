#!/bin/bash
# usage: login.sh 계정   실습용 비밀번호로 Kerberos 로그인을 한다(받은 티켓은 /tmp/ticket)
declare -A P=([manager]=Lab-Manager-07 [clerk]=Lab-Clerk-07 [itops]=Lab-Itops-07 [itops-adm]=Lab-ItopsAdm-07)
kdestroy -q 2>/dev/null
echo "${2:-${P[$1]}}" | kinit "$1" > /dev/null && echo "$1 로그인됨"
