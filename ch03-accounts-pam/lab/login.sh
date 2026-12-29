# 직원용 프로그램 market의 PAM 스택으로 로그인을 시험한다. usage: login.sh 이름 비밀번호 [횟수]
for i in $(seq ${3:-1}); do echo "$2" | pamtester market "$1" authenticate acct_mgmt 2>&1 | sed 's/^Password: //' | awk NF; done
