#!/bin/bash
# 정한 시간 동안 eBPF로 파일 접근을 관찰한다. usage: sudo ./watch.sh name|inode 파일 [초]
# name: 시스템 콜에 전달된 경로 문자열로 비교한다. inode: 커널이 여는 파일의 장치 번호와 inode 번호로 비교한다
f=$(readlink -f "$2"); s=${3:-15}; dev=$(( ($(stat -c %Hd "$f") << 20) | $(stat -c %Ld "$f") ))
case $1 in
name) p='tracepoint:syscalls:sys_enter_openat /str(args->filename) == "'$2'"/ { printf("%s uid=%-5d %-8s %s\n", strftime("%H:%M:%S", nsecs), uid, comm, str(args->filename)); }';;
inode) p='kprobe:security_file_open /((struct file *)arg0)->f_inode->i_ino == '$(stat -c %i "$f")' && ((struct file *)arg0)->f_inode->i_sb->s_dev == '$dev'/ { printf("%s uid=%-5d %-8s inode %d\n", strftime("%H:%M:%S", nsecs), uid, comm, ((struct file *)arg0)->f_inode->i_ino); }';;
esac
timeout --signal INT "$s" bpftrace -q -e "$p" | grep .
