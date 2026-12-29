# 12강 ASLR, NX, CFI

같은 코드를 보호 기능 몇 가지를 끈 설정과 켠 설정으로 빌드해, 실행할 때 무엇이 달라지는지 봅니다. 보호 기능의 표시를 읽는 작은 점검 프로그램으로 시스템의 실행 파일과 직접 만든 실행 파일을 점검합니다. 보호 기능을 우회하는 방법은 다루지 않습니다.

## 필요한 것

- 1강에서 준비한 실습 VM. Docker가 없다면 `sudo apt-get install -y docker.io docker-compose-v2`로 설치하고 `docker` 그룹에 들어간 뒤 다시 로그인합니다. 이미지에 gcc 13과 clang 18이 들어갑니다(처음 빌드할 때 몇 분 걸립니다).
- 6단계의 `PR_SET_MDWE`는 Linux 6.3 이상에서 동작합니다. `-fcf-protection`은 x86-64용 옵션입니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `Dockerfile`, `compose.yaml` | 컴파일러가 들어 있는 컨테이너 `lab`. 네트워크를 쓰지 않는다 |
| `Makefile` | 보호 기능 몇 가지를 끈 설정(OLD)과 켠 설정(NEW), CFI 설정 |
| `src/where.c`, `bits.py` | 코드, 데이터, 힙, libc, 스택의 주소를 출력하고, 몇 비트가 바뀌는지 센다 |
| `src/pages.c` | 권한이 없는 페이지 접근과 MDWE의 동작을 확인한다 |
| `src/table.c` | `const` 함수 포인터 배열에 쓴다 (RELRO) |
| `src/menu.c` | 타입이 다른 함수를 잘못 등록한 메뉴 (CFI) |
| `src/coupon.c`, `check.py` | 점검할 예제 프로그램과, 보호 기능이 켜졌는지 확인하는 점검 프로그램 |
| `run.sh` | 컨테이너 안에서 명령을 실행한다 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch12-mitigations ~/ch12 && cd ~/ch12
docker compose up -d --build
./run.sh make
for i in 1 2 3; do ./run.sh bin/where-old; done
for i in 1 2 3; do ./run.sh bin/where-new; done
./run.sh python3 bits.py bin/where-old
./run.sh python3 bits.py bin/where-new
./run.sh bin/pages maps
./run.sh bin/pages write-code
./run.sh bin/pages run-data
./run.sh bin/pages change
./run.sh bin/table-old; ./run.sh bin/table-new
./run.sh bin/menu-old 2
./run.sh bin/menu-cfi 0
./run.sh bin/menu-cfi 2
./run.sh python3 check.py bin/coupon-old bin/coupon-new
grep -c -w user_shstk /proc/cpuinfo   # 0이면 CPU나 커널이 Shadow Stack을 지원하지 않는다
./run.sh bash -c "python3 check.py --count /usr/bin/*"
./run.sh python3 check.py --need pie,nx,relro,canary,fortify bin/coupon-*; echo "exit $?"
docker compose down
cd ~ && rm -rf ~/ch12
```

주소는 실행할 때마다 다르므로 슬라이드의 값과 같지 않습니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `service "lab" is not running` | 이미지를 빌드하는 중이거나 실패함 | `docker compose up -d --build`를 다시 실행 |
| `Permission denied` (bin을 만들 때) | 실습 폴더의 소유자가 uid 1000이 아님 | `sudo chown -R 1000:1000 ~/ch12` |
| `bin/…: No such file or directory` | `make`를 건너뜀 | `./run.sh make` |

## 주의

`check.py`는 파일에 남은 표시만 읽습니다. 모두 켜져 있어도 코드에 오류가 없다는 뜻은 아닙니다. `--need`로 점검할 때 스크립트, 정적 링크한 파일, 없는 파일은 실패로 처리합니다. CI에서는 `echo` 없이 점검 명령만 실행해 종료 코드가 그대로 전달되게 합니다. 자신의 실습 VM에서만 실행합니다.
