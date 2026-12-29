# 24강 동적 분석과 EDR

모르는 프로그램을 네트워크를 끊은 컨테이너에서 실행해 관찰하고, 규칙으로 이상 행동을 탐지해 멈추는 작은 EDR을 만듭니다. **실행하는 프로그램은 이 실습을 위해 직접 만든 무해한 스크립트입니다.**

## 필요한 것

- Ubuntu 24.04 실습 VM (cgroup v2), Docker와 Docker Compose, 관리자 권한
- `sudo apt-get install -y bpftrace python3-yaml`

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `compose.yaml`, `box/` | 네트워크, 파일, 권한, 자원을 제한한 컨테이너와 실행할 프로그램 |
| `box/apps/` | 봄 달력(`calendar`, `sync`, `knock`)과 정상 프로그램 셋(`update-check`, `market-cli`, `notes-backup`) |
| `box.sh` | 컨테이너 안에서 명령을 실행한다 |
| `sensor.bt` | 커널에서 실행, 파일 열기, 접속을 기록하는 bpftrace 프로그램 |
| `watch.sh`, `noise.txt` | 센서를 켜고 프로그램 하나를 실행해 `logs/`에 기록한다. 원본은 `.raw`, `noise.txt`의 패턴으로 필터링한 기록은 `.log` 파일이다 |
| `events.py`, `tree.py` | 기록 읽기, 프로세스 트리 그리기 |
| `rules_loose.yml`, `rules.yml`, `detect.py` | 튜닝 전 규칙, 튜닝 후 규칙(상관 분석 포함), 규칙을 적용하는 프로그램 |
| `guard.py` | 기록을 실시간으로 읽고, critical이 나오면 컨테이너를 일시 정지한 뒤 증거를 모은다 |

## 실행 순서

```bash
sudo apt-get update && sudo apt-get install -y bpftrace python3-yaml
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch24-dynamic-edr ~/ch24 && cd ~/ch24
docker compose up -d --build
./box.sh sh -c "ls /sys/class/net; touch /opt/x; id -un"      # 격리 설정 확인
./box.sh find . /tmp -type f
./box.sh /opt/apps/calendar; sleep 4
./box.sh find . /tmp -type f -newer .market/token
docker compose restart -t 0; sleep 1                          # 컨테이너 초기화
./box.sh sh -c "strace -f -qq -e trace=execve,connect /opt/apps/calendar 2>&1"
for n in calendar update-check market-cli notes-backup; do sudo ./watch.sh $n; done
python3 tree.py calendar
python3 detect.py rules_loose.yml calendar update-check market-cli notes-backup
python3 detect.py rules.yml calendar update-check market-cli notes-backup
sudo python3 guard.py calendar                                # 탐지 즉시 일시 정지
docker compose ps
docker compose unpause; BAIT=0 docker compose up -d           # 미끼 토큰이 없는 컨테이너
sudo ./watch.sh calendar; python3 detect.py rules.yml calendar
docker compose down
cd ~ && sudo rm -rf ~/ch24
```

기록 건수와 시각(ms), PID는 실행할 때마다 다릅니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `bpftrace currently only supports running as the root user` | `sudo` 없이 실행함 | `sudo ./watch.sh calendar` |
| `docker-….scope`를 찾을 수 없다 | 컨테이너가 꺼졌거나 cgroup v1을 쓴다 | `docker compose up -d`, Ubuntu 24.04인지 확인 |
| `tracepoint not found: syscalls:sys_enter_creat` | ARM64 VM이다. 이 구조의 리눅스에는 `creat` 시스템 콜이 없다 | `sensor.bt`에서 `sys_enter_creat` 줄을 지운다. `openat`으로 기록된다 |
| `container … is paused` | 9단계의 일시 정지를 풀지 않음 | `docker compose unpause` |

## 주의

- 미끼 토큰은 가짜이고, 접속하는 주소는 문서용으로 예약된 대역입니다. 컨테이너에는 네트워크가 없습니다.
- 센서는 파일 열기 가운데 `openat`과 `creat`만 기록합니다. `read`와 `write`는 파일을 연 모드이고, 실제로 읽거나 쓴 데이터는 기록하지 않습니다. 파일 삭제와 이름 변경도 보지 않습니다.
- 컨테이너는 커널을 VM과 함께 씁니다. 실제로 의심스러운 파일을 이 컨테이너에서 실행하지 않습니다.
