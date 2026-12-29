# 파일의 소유자를 바꾸지 않고 계정을 지우면 무엇이 남는지, 새 계정이 같은 UID를 받으면 어떻게 되는지 본다
u=$(id -u olddev); userdel olddev 2>/dev/null
echo "files without an owner:"; find /home /srv -xdev -nouser -type f ! -name '.*' -printf '  uid %U  %p\n'
useradd -u "$u" -M newbie; echo "after adding newbie:"; ls -l /srv/deploy/notes.txt | awk '{print "  " $3, $NF}'
userdel newbie 2>/dev/null
