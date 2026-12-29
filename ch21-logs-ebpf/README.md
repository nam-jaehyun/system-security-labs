# 21강 로그, 감사, eBPF

로그의 어느 필드를 믿을 수 있는지 확인하고, 같은 파일을 읽는 동작을 auditd와 eBPF(bpftrace)로 관찰해 비교합니다. 로그를 다른 곳으로 보내 해시 체인으로 삭제와 변조를 찾아내고, 탐지 규칙을 표본으로 시험합니다.

## 필요한 것

- Ubuntu 24.04 LTS인 실습 VM, Docker와 Docker Compose, auditd, bpftrace

```bash
sudo apt-get update && sudo apt-get install -y auditd bpftrace
```

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `customers.csv` | 접근을 관찰할 회원 파일. 내용은 가상 데이터다 |
| `read3.sh` | 같은 파일을 세 가지 방법으로 읽는다: 일반 권한, sudo, 심볼릭 링크 |
| `watch.sh` | eBPF로 파일을 여는 동작을 관찰한다. 경로 문자열로 비교하는 방식(`name`)과 장치 번호, inode 번호로 비교하는 방식(`inode`)이 있다 |
| `compose.yaml`, `collector/` | 로그를 받는 컨테이너. 해시 체인으로 저장하고(`collect.py`) 처음부터 다시 계산해 검증한다(`verify.py`) |
| `90-market.conf` | rsyslog가 `market`과 `sshd`의 로그를 보내게 하는 설정 |
| `rules.py`, `allow.txt`, `detect.py`, `sample/` | 탐지 규칙 세 가지, 회원 파일을 읽어도 되는 사용자와 프로그램의 허용 목록, 시험 스크립트, 직접 만든 표본(공격, 정상) |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch21-logs-ebpf ~/ch21 && cd ~/ch21
docker compose up -d

# 로그의 필드
logger -t market "order 1017 paid"
(echo "Accepted password for root from 203.0.113.9"; sleep 1) | logger -t sshd   # 식별자를 위조한 로그
journalctl -t sshd -n 1 -o json | python3 -m json.tool

# auditd
sudo auditctl -a always,exit -F arch=b64 -F path=$PWD/customers.csv -F perm=rwa -k customers
./read3.sh $PWD/customers.csv
sudo ausearch -k customers --format text

# eBPF: 창 두 개에서 아래 명령을 하나씩 실행하고, 15초 안에 또 다른 창에서 ./read3.sh $PWD/customers.csv를 실행한다
sudo ./watch.sh name  $PWD/customers.csv
sudo ./watch.sh inode $PWD/customers.csv

# 권한 거부
sudo auditctl -a always,exit -F arch=b64 -S openat -F exit=-EACCES -F auid=$UID -k denied
cat /etc/shadow
sudo ausearch -k denied --format text | grep shadow

# 로그 전송과 해시 체인
sudo cp 90-market.conf /etc/rsyslog.d/ && sudo systemctl restart rsyslog
for i in 1 2 3 4 5; do logger -t market "order 20$i paid"; done
docker compose exec -T collector python /app/verify.py
docker compose exec -T collector python /app/verify.py 3           # 읽어 온 사본에서 셋째 줄을 지우고 검증한다

# 수집 컨테이너가 멈춘 동안의 로그. rsyslog는 30초 간격으로 다시 연결하므로 잠시 기다린 뒤 확인한다
docker compose stop collector; logger -t market "order 206 paid"; docker compose start collector
sleep 35; logger -t market "order 207 paid"; sleep 3
docker compose exec -T collector tail -2 /logs/chain.log

# 탐지 규칙. 공격 표본과 정상 표본에서 정탐, 오탐, 미탐을 센다
python3 detect.py
echo "root /usr/bin/rsync" >> allow.txt; python3 detect.py          # 정상 작업인 동기화를 허용 목록에 넣는다

# 되돌리기
sudo rm /etc/rsyslog.d/90-market.conf && sudo systemctl restart rsyslog
sudo auditctl -D -k customers; sudo auditctl -D -k denied
docker compose down -v
cd ~ && rm -rf ~/ch21
```

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `auditctl: command not found` | auditd를 설치하지 않음 | `sudo apt-get install -y auditd` |
| `ausearch`가 `<no matches>` | 규칙을 추가하기 전에 읽었거나 `-k`의 키가 다름 | `sudo auditctl -l`로 확인하고 다시 읽는다 |
| `watch.sh`에 출력이 없다 | 관찰 시간(기본 15초)이 지났거나, `name` 방식에서 경로 문자열이 다름 | 다시 실행하고 `watch.sh`에 준 것과 같은 절대 경로로 읽는다 |
| collector에 로그가 오지 않는다 | rsyslog를 재시작하지 않음 | `sudo rsyslogd -N1`로 설정을 확인하고 `sudo systemctl restart rsyslog` |

## 주의

- `log_quiet`는 표본 안의 두 로그 사이 간격을 봅니다. 운영에서는 `now`에 현재 시각을 넣어 주기적으로 실행해야 로그가 아직 끊겨 있을 때도 경고합니다.
- 프로그램이 아주 빨리 끝나면 journald가 프로세스 정보를 읽지 못해 `_COMM` 필드가 비기도 합니다. 그래서 `sleep 1`로 잠시 실행 상태를 유지합니다.
- `logger`로 남긴 로그는 실습 VM의 시스템 로그에 남습니다. 실습용으로 만든 VM이 아니면 하지 않습니다.
- auditd와 bpftrace를 이 실습 때문에 설치했다면 `sudo apt-get purge -y auditd bpftrace`로 지울 수 있습니다.
- 실습에서는 로그를 같은 VM 안의 컨테이너로 보냅니다. 다른 서버로 보낼 때는 TLS로 암호화하고 로그 서버의 인증서를 확인합니다.
