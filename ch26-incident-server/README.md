# 26강 종합: 침해 서버 조사

로그 서버의 경고 한 줄에서 시작해, 하늘마켓의 쇼핑몰 서버가 어떻게 침해되었는지 조사합니다. 실행 중인 서버에서 증거를 수집하고, 외부 로그와 비교해 타임라인을 만들고, 새 서버로 복구한 뒤 보고서로 마무리합니다. **가상의 사고입니다.** 흔적은 `practice-marker-26` 표시를 넣은 텍스트 파일과 가상 로그, 이름을 바꾼 `sleep` 프로그램이고, 동작하는 악성 기능은 없습니다.

## 필요한 것

- Ubuntu 24.04 실습 VM, Docker와 Docker Compose

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `compose.yaml`, `server/` | 조사할 서버(shop-1), 로그 서버(log-1), 새 서버(shop-new). 네트워크에 연결되지 않는다 |
| `server/plant.py` | 공격자의 흔적과 로그를 만드는 스크립트. 답이 적혀 있으니 끝까지 해 본 뒤에 연다 |
| `collect.sh` | 사라지기 쉬운 것부터 `case/`로 수집하면서 `evidence.txt`에 해시를 적는다. `case/`나 `evidence.txt`가 이미 있으면 멈춘다 |
| `lib26.py` | 수집한 사본을 읽는 함수 |
| `gaps.py`, `changed.py` | 지워진 로그의 시간대, 기준선(배포한 날의 해시 목록)과 다른 파일 |
| `who.py`, `timeline.py`, `ioc.txt` | 한 주소의 웹 요청, 타임라인, 침해 지표(IoC)로 쓸 공격자의 주소 |
| `scope.py`, `alerts.py` | 같은 주소와 통신한 서버, 탐지 규칙이 경고를 냈을 시각 |
| `verify.sh` | 새 서버의 파일을 기준선과 비교한다 |
| `report-template.md` | 보고서 양식 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch26-incident-server ~/ch26 && cd ~/ch26
docker compose up -d --build
./collect.sh
cat case/1-processes.txt
tar -xOf case/3-files.tar etc/systemd/system/net-helper.service
python3 gaps.py
tar -xOf case/3-files.tar var/log/auth.log | tail -4
python3 changed.py
tar -xOf case/3-files.tar etc/cron.d/logrotate-daily
grep upload.php case/outside/web.log
python3 who.py 203.0.113.50
grep 'for .* from 203' case/outside/auth.log
grep ,172.16.10.11, case/outside/firewall.csv | cut -d, -f3 | sort | uniq -c
python3 timeline.py ioc.txt
python3 scope.py 203.0.113.61 203.0.113.77
mkdir -p re && tar -xf case/3-files.tar -C re var/backups/members.sql
tar czf - -C re var/backups/members.sql | wc -c
python3 alerts.py
docker compose --profile new up -d --build shop-new
./verify.sh
sha256sum -c evidence.txt --quiet && echo evidence unchanged
cp report-template.md report.md
docker compose --profile new down
cd ~ && rm -rf ~/ch26
```

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `service "shop-1" is not running` | 컨테이너가 종료됨 | `docker compose up -d --build` |
| `No such file or directory: 'case/…'` | 증거를 수집하지 않음 | `./collect.sh` |
| `service "shop-new" is not running` | 새 서버를 실행하지 않음 | `docker compose --profile new up -d --build shop-new` |
| `rm`이 삭제할지 묻거나 거부한다 | `case/`의 파일을 읽기 전용으로 바꿔 두었음 | `rm -rf`를 쓴다 |
| `evidence.txt` 확인에서 FAILED가 나온다 | 수집한 뒤 사본이 바뀜 | `case`와 `evidence.txt`를 다른 폴더로 함께 옮겨 보관하고, 바뀐 원인을 확인한 뒤 다시 수집한다 |
| `case or evidence.txt already exists` | 이미 수집한 증거가 있음 | 둘을 다른 폴더로 함께 옮겨 보관한 뒤 다시 실행한다 |

## 주의

- 실제 사고에서 수집한 사본에는 고객과 직원의 개인정보가 들어 있습니다. 볼 수 있는 사람을 정하고, 저장소나 메신저에 올리지 않습니다.
- 신고 기한과 절차는 바뀝니다. 실제 사고에서는 한국인터넷진흥원과 개인정보보호위원회의 최신 안내를 확인합니다.
