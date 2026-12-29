# 2강 운영체제의 보안 구조

프로그램이 커널에 보내는 요청(시스템 콜)을 strace로 추적하고, 거부를 만들어 파일 권한과 보안 모듈 가운데 어느 쪽이 거부했는지 구분합니다. 커널의 설정은 읽기만 합니다.

## 필요한 것

- 1강에서 준비한 실습 VM (Ubuntu 24.04). `strace`가 없으면 `sudo apt-get install -y strace`로 설치합니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `hello.txt` | cat으로 읽을 파일 |
| `who.py` | 실행 중인 프로세스의 자격 증명(UID, 그룹, Capabilities)과 seccomp 상태를 `/proc`에서 읽는다 |
| `space.py` | 부모와 자식이 같은 주소에서 서로 다른 값을 보는 것을 확인한다 |
| `maps.py` | 자기 주소 공간의 주요 영역과 권한을 보여 주고, 쓰기와 실행이 모두 가능한 영역이 있는지 센다 |
| `once.py` | 파일을 연 뒤 권한을 회수해도 열어 둔 fd로 읽히는지 본다 |
| `peek.sh` | 같은 사용자의 프로세스를 추적할 때 Yama가 거부하는지 본다 |
| `knobs.sh` | 커널 보안 설정을 읽어 기준값과 비교한다 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch02-os-structure ~/ch02 && cd ~/ch02
strace -o cat.txt -e trace=openat,read,write,close cat hello.txt; tail -8 cat.txt
strace -c -S calls -U calls,errors,name -o count.txt ls /usr > /dev/null; head -8 count.txt   # 더 해 보기
strace -e trace=openat cat /etc/shadow 2>&1 | grep shadow
strace -e trace=kill kill -0 1 2>&1 | head -2
strace -e trace=fchownat chown root hello.txt 2>&1 | head -1
sudo strace -e trace=openat cat /etc/shadow 2>&1 | grep "shadow"
python3 who.py
python3 space.py
python3 maps.py
python3 once.py
./peek.sh
cat /sys/kernel/security/lsm; echo
unshare -Ur id
sudo journalctl -k --since -1min --no-pager | grep -oE "ptrace attach.*|info=.*profile\" |target=.*"
./knobs.sh
cd ~ && rm -rf ~/ch02
```

주소, PID, 시스템 콜의 횟수는 실행할 때마다 다릅니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `strace: command not found` | 최소 설치한 서버 | `sudo apt-get install -y strace` |
| `unshare -Ur id`가 `uid=0`을 출력한다 | User Namespace 제한이 꺼져 있거나, 허용하는 AppArmor 프로필이 적용됨 | `sysctl kernel.apparmor_restrict_unprivileged_userns`가 1인지, `sudo aa-status`에 어떤 프로필이 있는지 확인한다 |
| 9단계의 로그가 비어 있다 | 1분이 지났음 | `./peek.sh`와 `unshare -Ur id`를 다시 실행하고 바로 본다 |

## 주의

`strace`는 프로그램을 크게 느리게 만듭니다. 운영 서버에서는 꼭 필요할 때 짧게만 씁니다.
