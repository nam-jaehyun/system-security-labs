# Fedora의 정책 파일을 조회한다. 실행하는 명령을 #으로 먼저 보여 준다
ask() { echo "# $*"; "$@" 2>&1; }
A="sesearch -A -s httpd_t -c file -p read -t"
case $1 in
labels) seinfo | grep -E 'Types:|Allow:' | awk '{printf "%s %s   ", $1, $2} END {print ""}'; ask matchpathcon /var/www/html/index.html /home/hana/index.html /etc/shadow | tr '\t' ' ';;
rules) ask $A httpd_sys_content_t | head -2; ask $A shadow_t; echo "($($A shadow_t | grep -c allow) rules)"; ask sesearch -T -s init_t -t httpd_exec_t -c process;;
why) grep -o 'denied  {[^}]*}\|tcontext=[^ ]*' /avc.txt | paste - - | tr '\t' ' '; audit2why -p /etc/selinux/targeted/policy/policy.* < /avc.txt | grep -o 'setsebool.*'
     ask sesearch -A -s httpd_t -t http_port_t -c tcp_socket -p name_connect | grep '\[ httpd_';;
*) echo "labels | rules | why";;
esac
