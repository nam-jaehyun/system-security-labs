# 7강 Active Directory

Samba로 작은 Active Directory 도메인을 만들어 Kerberos로 로그인하고, 받은 티켓(Ticket)을 살펴봅니다. 도메인에 일부러 넣어 둔 설정 실수 아홉 가지를 일반 사용자의 권한으로 찾아 고칩니다.

## 필요한 것

- 1강에서 준비한 실습 VM과 Docker. Docker가 없으면 `sudo apt-get install -y docker.io docker-compose-v2 docker-buildx`로 설치하고 `sudo usermod -aG docker $USER` 뒤에 다시 로그인합니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `compose.yaml` | 도메인 컨트롤러(dc)와 직원의 PC(pc) |
| `dc/start.sh`, `dc/seed.sh` | 도메인을 만들고 조직, 계정, 설정 실수를 채운다 |
| `dc/gpo.sh`, `dc/gpo.json` | 그룹 정책 개체(GPO) 하나를 만들어 PC 조직 단위에 연결한다 |
| `dc/fix.sh` | 점검에서 나온 것을 고친다. 보고서 서비스 계정의 비밀번호 만료도 켠다(실제 서비스라면 만료일 전에 바꿀 담당자를 정하거나 gMSA로 옮긴다) |
| `dc/log.py` | 도메인 컨트롤러의 인증 로그를 한 줄씩 보여 준다 |
| `pc/login.sh` | 실습용 비밀번호로 로그인한다 |
| `pc/tickets.sh` | 받은 티켓과 티켓의 암호 방식을 보여 준다 |
| `pc/audit.py`, `pc/path.py` | 설정 실수 점검, Domain Admins까지 이어진 그룹 경로 확인 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch07-active-directory ~/ch07 && cd ~/ch07
docker compose up -d --build                     # DC가 준비될 때까지 기다린다 (1~3분)
docker compose exec dc samba-tool user list
docker compose exec dc samba-tool ou list
docker compose exec pc host -t SRV _kerberos._tcp.corp.market.example.com
docker compose exec pc ./login.sh manager
docker compose exec pc klist
docker compose exec pc smbclient //dc1.corp.market.example.com/sysvol --use-krb5-ccache=/tmp/ticket -c "ls"
docker compose exec pc kvno HTTP/report.corp.market.example.com
docker compose exec pc ./tickets.sh
docker compose exec dc bash /lab/gpo.sh
docker compose exec pc smbclient //dc1.corp.market.example.com/sysvol --use-krb5-ccache=/tmp/ticket -c "cd corp.market.example.com/Policies; ls"
docker compose exec pc python3 audit.py
docker compose exec pc python3 path.py clerk
docker compose exec pc python3 path.py svc-report
docker compose exec pc python3 path.py manager
docker compose exec dc bash /lab/fix.sh
docker compose exec pc python3 audit.py
docker compose exec pc ./login.sh manager
docker compose exec pc kvno HTTP/report.corp.market.example.com
docker compose exec pc ./tickets.sh
docker compose exec pc ./login.sh clerk wrong
docker compose exec pc ./login.sh nobody wrong
docker compose exec dc python3 /lab/log.py 2
docker compose down -v
cd ~ && rm -rf ~/ch07
```

계정이 나오는 순서와 정책의 번호(GUID)는 만들 때마다 다릅니다.

보고서 서비스의 티켓이 처음에 RC4로 나오는 것은 Samba 4.19의 결과입니다. 2026년 4월 이후의 업데이트를 적용한 윈도우 DC는 암호 방식을 지정하지 않은 계정에 AES만 씁니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `dependency failed to start: container … is unhealthy` | DC가 아직 준비되지 않음 | `docker compose logs dc`를 보고 `docker compose up -d`를 다시 |
| `No credentials cache found` | 받은 티켓이 없음 | `docker compose exec pc ./login.sh manager` |
| `Clock skew too great` | DC와 시계가 어긋남 | 실제 도메인에서 만나는 오류다. DC와 시각을 동기화한다 (이 실습의 두 컨테이너는 VM의 시계를 함께 쓴다) |
| `Server not found in Kerberos database` | 서비스 이름을 줄여 적음 | `dc1.corp.market.example.com`처럼 전체 이름으로 접속 |

## 주의

실습 파일의 비밀번호는 이 컨테이너 안에서만 쓰는 값입니다. 다른 곳에 쓰지 않습니다. 회사나 학교의 도메인을 점검하려면 먼저 승인을 받습니다.
