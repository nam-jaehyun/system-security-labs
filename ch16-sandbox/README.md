# 16강 seccomp와 샌드박스

작은 영수증 서비스에 systemd 샌드박싱 설정을 하나씩 추가하면서, 서비스가 할 수 있는 일과 `systemd-analyze security` 점수가 어떻게 달라지는지 봅니다. 이어서 seccomp, Landlock, 권한 분리를 짧은 C 프로그램에 직접 적용해 봅니다. 서비스 설정은 `/run`에만 두고 마지막에 모두 지웁니다.

## 필요한 것

- 1강에서 준비한 실습 VM (Ubuntu 24.04, systemd 255). Docker가 없다면 `sudo apt-get install -y docker.io docker-compose-v2`로 설치하고 `docker` 그룹에 들어간 뒤 다시 로그인합니다. C 예제를 빌드하고 실행할 때만 컨테이너를 씁니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `app/receipt.py` | 영수증 서비스(127.0.0.1:8016). `/probe`는 이 서비스가 할 수 있는 일 일곱 가지를 시험해 보여 준다 |
| `app/secret.key` | 외부에 노출되면 안 되는 파일(연습용 문자열) |
| `unit/receipt.service` | 아무 제한도 없는 서비스 |
| `unit/10-files.conf`, `20-kernel.conf`, `30-syscalls.conf` | 파일, 네트워크와 커널 기능, 시스템 콜을 차례로 제한하는 설정 |
| `unit/too-tight.conf` | 일부러 과도하게 제한한 설정 |
| `service.sh` | 서비스를 만들고, 설정을 추가하고 빼고, 점수를 보고, 모두 지운다 |
| `src/filter.c`, `src/land.c`, `src/split.c` | seccomp, Landlock, 권한 분리 예제 |
| `run.sh` | 컨테이너 안에서 C 예제를 빌드하고 실행한다 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch16-sandbox ~/ch16 && cd ~/ch16
docker compose up -d --build && ./run.sh make
sudo ./service.sh up
curl -s "127.0.0.1:8016/receipt?no=1001"
curl -s 127.0.0.1:8016/probe; sudo ./service.sh score
sudo ./service.sh add 10-files;    curl -s 127.0.0.1:8016/probe; sudo ./service.sh score
sudo ./service.sh add 20-kernel;   curl -s 127.0.0.1:8016/probe; sudo ./service.sh score
sudo ./service.sh add 30-syscalls; curl -s 127.0.0.1:8016/probe; sudo ./service.sh score
curl -s "127.0.0.1:8016/receipt?no=1002"; sudo ls -l /var/lib/private/receipt
sudo ./service.sh add too-tight;   systemctl show receipt -p Result -p ExecMainStatus
sudo ./service.sh drop too-tight
./run.sh bin/filter errno; ./run.sh bin/filter kill; echo "exit $?"
./run.sh bin/land
./run.sh bin/split work/good.txt work/bad.txt work/good.txt
sudo ./service.sh down
systemctl status receipt; sudo ls -d /opt/receipt /var/tmp/receipt /var/lib/private/receipt   # 모두 없다고 나오면 된다
docker compose down
cd ~ && rm -rf ~/ch16
```

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `read home key`가 처음부터 막힌다 | 폴더가 `/home/student/ch16`이 아님 | `app/receipt.py`의 경로를 내 폴더로 바꾼 뒤 `up` |
| 점수가 조금 다르다 | systemd 버전에 따라 평가 항목이 다름 | 점수보다 단계마다 `/probe`의 차단 결과와 정상 요청(`/receipt`)을 확인한다 |
| `Address already in use` | 8016번을 쓰는 다른 프로그램이 있음 | `sudo ss -tlnp 'sport = :8016'`으로 찾아 종료한다 |

## 주의

처음 상태의 서비스는 root 권한으로 실행됩니다. 127.0.0.1에만 열려 있지만, 실습이 끝나면 `sudo ./service.sh down`으로 꼭 지웁니다. 내 실습 VM에서만 실행합니다.
