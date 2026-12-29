# 디렉터리 권한: 읽을 수 없는 파일도 디렉터리에 쓸 수 있으면 지운다. sticky bit를 붙이면 거부된다. usage: dir.sh plain|sticky
as() { u=$1; shift; setpriv --reuid $u --regid $u --init-groups "$@" 2>&1; }
[ "$1" = sticky ] && chmod +t /srv/box || chmod -t /srv/box
as manager true; install -m 600 -o manager -g finance /dev/null /srv/box/order.txt
stat -c '%A %U:%G %n' /srv/box /srv/box/order.txt
echo "packer reads:   $(as packer cat /srv/box/order.txt | sed 's/.*: //')"
x=$(as packer rm -f /srv/box/order.txt | sed 's/.*: //'); echo "packer deletes: ${x:-done}"
[ -e /srv/box/order.txt ] && echo "order.txt is still there" || echo "order.txt is gone"; rm -f /srv/box/order.txt
