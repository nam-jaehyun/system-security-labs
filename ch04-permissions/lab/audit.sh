# 권한을 점검한다. 해당하는 것만 출력한다
n=0; say() { while read -r l; do echo "$1  $l"; n=$((n+1)); done; }
say "writable-by-all " < <(find /srv /etc /usr/local -xdev -type f -perm -0002 -printf '%M %u:%g %p\n' | sort -k3)
say "dir-no-sticky   " < <(find /srv /var /tmp -xdev -type d -perm -0002 ! -perm -1000 -printf '%M %u:%g %p\n')
say "secret-readable " < <(find /srv /etc -xdev -type f \( -name '*.key' -o -name '*.ini' -o -name '*.env' \) -perm -0004 -printf '%M %u:%g %p\n' | sort -k3)
say "unknown-setuid  " < <(find / -xdev -type f -perm /6000 | while read -r f; do dpkg -S "$f" >/dev/null 2>&1 || dpkg -S "${f#/usr}" >/dev/null 2>&1 || echo "$f"; done)
say "file-capability " < <(getcap -r / 2>/dev/null)
say "extra-acl       " < <(getfacl -Rsp /srv 2>/dev/null | sed -n 's/^# file: //p')
echo "found: $n"
