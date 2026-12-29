# auditor 한 사용자에게만 읽기 권한을 추가하고, ACL이 어떻게 바뀌는지 본다. usage: acl.sh show|give|mask|undo
f=/srv/finance/sales.txt
case $1 in
give) setfacl -m u:auditor:x /srv/finance; setfacl -m u:auditor:r $f;;
mask) chmod g-r $f;;
undo) setfacl -b $f /srv/finance; chmod 640 $f; chmod 750 /srv/finance;;
esac
ls -l $f | cut -d' ' -f1,3-4,9-; getfacl -cp $f | sed 's/\t\+/    /' | awk NF
