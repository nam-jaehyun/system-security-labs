# 20강 취약점과 패치 관리

서버 세 대의 패키지 목록과 취약점 데이터를 비교해 고칠 것을 찾고, CVSS 점수만 볼 때와 KEV, EPSS, 외부 노출을 함께 볼 때 순서가 어떻게 달라지는지 봅니다. 갱신한 뒤에도 이전 라이브러리를 쓰는 프로세스를 찾고, 예외 목록에서 다시 검토할 것을 찾습니다.

## 필요한 것

- Ubuntu 24.04 LTS인 실습 VM, Docker와 Docker Compose

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `servers/*.txt` | 서버 세 대의 패키지 목록. **연습용으로 만든 것**이다 |
| `data/advisories.csv` | 취약점 15개의 실제 데이터(2026-12-26에 받아 저장) |
| `match.py` | 패키지 버전을 비교해 고칠 것을 찾는다 |
| `score.py` | CVSS 4.0 벡터에 위협·환경 지표를 더해 점수를 계산한다 |
| `rank.py` | 고칠 것에 기한을 붙인다(`cvss`, `ours`) |
| `lab/`, `compose.yaml` | Ubuntu 24.04 출시 때의 libssl을 쓰는 연습용 서비스 |
| `stale.py` | 갱신 뒤에도 이전 라이브러리를 쓰는 프로세스를 찾는다 |
| `kernel.sh` | 실행 중인 커널을 설치된 커널, 수정 버전과 비교하고 Livepatch의 상태를 본다 |
| `exceptions.csv`, `due.py` | 예외 목록, 다시 검토할 예외 찾기 |

데이터의 출처: 수정 버전과 CVSS 3.1 점수는 [Ubuntu CVE](https://ubuntu.com/security/cves), EPSS는 [FIRST](https://www.first.org/epss/), 악용이 확인된 취약점은 [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog). EPSS는 매일 바뀌므로 실제로 쓸 때는 새로 받습니다.

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch20-patch ~/ch20 && cd ~/ch20
docker compose up -d --build

python3 match.py web1
docker compose exec -T lab python3 score.py
python3 rank.py cvss
python3 rank.py ours

docker compose exec -T lab dpkg-query -W libssl3t64
docker compose exec -T lab python3 stale.py
docker compose exec -T lab sh -c "apt-get install -y libssl3t64 >/dev/null && dpkg-query -W libssl3t64"
docker compose exec -T lab python3 stale.py       # 갱신했지만 이전 파일을 쓰고 있다
docker compose restart lab
docker compose exec -T lab python3 stale.py
docker compose logs lab --no-log-prefix           # 전후의 버전이 같다

./kernel.sh
python3 due.py 2026-12-27

docker compose down --rmi all
cd ~ && rm -rf ~/ch20
```

갱신으로 설치되는 버전과 커널 버전은 실습하는 날에 따라 다릅니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `Version '3.0.13-0ubuntu3' … was not found` | 그 버전이 패키지 목록에 없음 | `apt-cache madison libssl3t64`로 설치할 수 있는 버전을 보고 `lab/Dockerfile`을 고친다 |
| 갱신한 뒤에도 버전이 그대로다 | 패키지 목록이 비었거나 오래됨 | `docker compose exec -T lab apt-get update` 뒤에 갱신 명령을 다시 실행한다 |
| `stale.py`가 0개라고 한다 | 갱신이 되지 않았거나 이미 재시작했음 | `dpkg-query`로 버전부터 확인한다 |
| `kernel.sh`가 수정 버전을 비교하지 않는다 | Ubuntu 24.04의 기본(generic 6.8) 커널이 아님 | [Ubuntu CVE](https://ubuntu.com/security/cves)에서 쓰는 커널 계열의 수정 버전을 찾는다 |
| `python3 match.py`가 `dpkg`를 찾지 못한다 | Ubuntu나 Debian이 아닌 곳에서 실행함 | 실습 VM에서 실행한다 |

## 주의

`rank.py`의 기한과 기준값(3일, 14일, EPSS 0.1)은 연습을 위해 정한 것입니다. 실제로는 서버의 역할과 운영 인력에 맞춰 정합니다. 외부에서 로그인 없이 접근할 수 있는지는 서버의 위치와 CVSS 벡터(AV:N, PR:N)로 추정하므로, 실제로는 취약한 기능을 쓰는지도 확인합니다. 공격 코드는 들어 있지 않습니다.
