# 같은 비밀번호를 쓰는 두 계정의 해시를 나란히 보여 준다. 해시는 앞 12자만 표시한다
ls -l /etc/passwd /etc/shadow | awk '{print $1, $3, $4, $NF}'
for u in manager packer; do grep "^$u:" /etc/shadow | awk -F: '{split($2, h, "$"); printf "%-8s id=%s  cost=%s  salt=%s  hash=%s...\n", $1, h[2], h[3], h[4], substr(h[5], 1, 12)}'; done
