# 로그인 실패 기록을 보거나 지운다. usage: lock.sh show|reset 이름
[ "$1" = reset ] && faillock --user "$2" --reset && echo "reset $2" || faillock --user "$2" | sed 's/  *$//'
