# 함께 쓰는 디렉터리에 만든 파일의 그룹: setgid가 없을 때와 있을 때
for d in /srv/box /srv/label; do setpriv --reuid packer --regid packer --init-groups touch $d/new.txt; stat -c '%A %U:%G %n' $d $d/new.txt; rm -f $d/new.txt; done
