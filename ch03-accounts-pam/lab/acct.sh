# 비밀번호를 묻지 않고 PAM의 account 단계만 확인한다(SSH 키 로그인도 거치는 단계). usage: acct.sh 이름
printf '%-9s' "$1"; pamtester market "$1" acct_mgmt 2>&1 | awk NF | tail -1
