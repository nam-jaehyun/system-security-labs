# 1강 위협 모델과 실습 환경

서버의 상태를 항목마다 기록해 기준선을 만들고, 나중에 만든 목록과 비교해 생긴 것과 사라진 것을 찾습니다. 열린 포트마다 필요한 이유를 기록하고, 이유가 없는 포트를 찾습니다.

## 필요한 것

- Ubuntu 24.04 LTS, 4 vCPU, 메모리 8GB, 디스크 60GB인 실습 VM. 처음에는 `git`만 설치하고, 마지막 단계에서 뒤의 실습에 쓸 Docker를 설치하고 기준선과 비교합니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `inventory.sh` | 로그인할 수 있는 계정, 권한이 큰 그룹, 열린 포트, 실행 중인 서비스, setuid 파일, 예약 작업, 직접 설치한 프로그램의 목록을 만든다 |
| `changed.sh` | 두 목록을 비교해 달라진 항목만 보여 준다 |
| `owner.sh` | 파일마다 어느 패키지가 설치했는지 확인한다. 찾지 못하면 `(패키지 없음)`으로 나온다 |
| `demo.sh` | 임시 웹 서버, 프로그램, 예약 작업을 하나씩 만들고 지운다 |
| `allow.csv`, `why.py` | 열린 포트마다 필요한 이유와 담당을 적은 파일, 이유가 없는 포트를 찾는 프로그램 |

## 실행 순서

```bash
sudo apt-get update && sudo apt-get install -y git
cd ~
git clone https://github.com/nam-jaehyun/system-security-labs
cp -r system-security-labs/ch01-baseline ~/ch01 && cd ~/ch01
sudo ./inventory.sh base
cat base/open-ports
./owner.sh < base/setuid-files
systemd-analyze security --no-pager
sudo ./demo.sh up
sudo ./inventory.sh now > /dev/null; ./changed.sh base now
./owner.sh /usr/local/bin/demo-report /etc/cron.d/demo-report
python3 why.py now
sudo ./demo.sh down
sudo ./inventory.sh now > /dev/null; ./changed.sh base now
sudo apt-get install -y docker.io docker-compose-v2   # 뒤의 실습에서 쓴다
sudo usermod -aG docker $USER                          # 로그아웃한 뒤 다시 로그인하면 적용된다
sudo ./inventory.sh now > /dev/null; ./changed.sh base now   # 승인한 변경만 보이는지 확인한다
cd ~ && rm -rf ~/ch01
```

Docker까지 설치한 상태로 VM의 스냅숏을 하나 더 만들어 둡니다. 뒤의 실습은 이 상태에서 시작합니다.

목록의 개수는 설치한 패키지에 따라 다릅니다. `inventory.sh`는 `apt`를 쓸 때 잠깐 실행됐다가 스스로 꺼지는 `packagekit` 서비스를 목록에서 뺍니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `open-ports`에 프로그램 이름이 없다 | `inventory.sh`를 `sudo` 없이 실행함 | `sudo`를 붙여 다시 실행한다 |
| `이미 만들어져 있다` | `up`을 두 번 실행함 | `sudo ./demo.sh down` 뒤에 다시 실행한다 |
| 정리한 뒤에도 달라진 항목이 있다 | 그 사이에 업데이트나 다른 변경이 있었음 | 달라진 항목의 원인을 찾는다 (`/var/log/apt/history.log`) |

## 주의

`demo.sh`만 서버에 파일과 서비스를 만들고 지웁니다. 나머지 도구는 상태를 읽어 실습 폴더에 기록하거나 출력합니다. 내 실습 VM에서만 실행합니다.
