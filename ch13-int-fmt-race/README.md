# 13강 정수, 포맷 스트링, 레이스 컨디션

틀린 코드(old)와 고친 코드(new)에 같은 입력을 주고 결과를 비교합니다. 정수 오버플로, 부호가 바뀌는 형 변환, 포맷 스트링 취약점, 확인과 사용 사이에 파일이 바뀌는 TOCTOU, 두 스레드의 데이터 레이스를 다룹니다. 컴파일러 경고와 Sanitizer로 찾거나 직접 실행해 보고, 안전한 함수로 고칩니다. 잘못된 크기와 값을 출력하는 데까지만 하고, 메모리를 실제로 손상시키는 코드는 넣지 않았습니다.

## 필요한 것

- 1강에서 준비한 실습 VM. Docker가 없다면 `sudo apt-get install -y docker.io docker-compose-v2`로 설치하고 `docker` 그룹에 들어간 뒤 다시 로그인합니다. 이미지에 gcc 13과 clang 18이 들어갑니다(처음 만들 때 몇 분 걸립니다).

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `Dockerfile`, `compose.yaml` | 컴파일러가 든 컨테이너 `lab`. 네트워크를 쓰지 않는다 |
| `Makefile` | 예제 7개와, Sanitizer를 켠 4개를 빌드한다. `make warn`은 경고만 보여 준다 |
| `src/total.c`, `src/alloc.c`, `src/copy.c` | 합계, 크기, 길이를 계산하는 예제 |
| `src/notice.c` | 직원이 적은 안내 문구를 출력한다 |
| `src/report.c`, `race.sh` | 확인과 쓰기 사이에 파일이 바뀌는 경우 (TOCTOU) |
| `src/inside.c`, `inside.sh` | 정해 둔 디렉터리 안의 파일만 열기 (openat2) |
| `src/count.c` | 두 스레드가 재고를 판매하는 예제 (데이터 레이스) |
| `run.sh` | 컨테이너 안에서 명령을 실행한다 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch13-int-fmt-race ~/ch13 && cd ~/ch13
docker compose up -d --build
./run.sh make
./run.sh bin/total old 2 18000
./run.sh bin/total old 120000 18000          # 음수가 된 합계
./run.sh bin/total-ubsan old 120000 18000    # 오버플로가 난 줄을 알려 준다
./run.sh bin/total new 120000 18000
./run.sh bin/alloc old 67108865              # 필요한 크기와 할당된 크기
./run.sh bin/alloc-isan old 67108865
./run.sh bin/alloc new 67108865
./run.sh bin/copy old 100; ./run.sh bin/copy old -1; ./run.sh bin/copy new -1
./run.sh make warn                           # 경고만 보기
./run.sh bin/notice old "오늘만 50% off"
./run.sh bin/notice new "오늘만 50% off"
./run.sh ./race.sh old; ./run.sh ./race.sh new
./run.sh ./inside.sh old; ./run.sh ./inside.sh new
for i in 1 2 3; do ./run.sh bin/count old; done
./run.sh bin/count-tsan old
./run.sh bin/count new
docker compose down
cd ~ && rm -rf ~/ch13
```

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `service "lab" is not running` | 이미지를 만드는 중이거나 실패함 | `docker compose up -d --build`를 다시 실행 |
| `남은 재고`가 언제나 0 | 이번 실행에서 겹치지 않았을 수 있음 | `./run.sh bin/count-tsan old`로 데이터 레이스가 있는지 확인 |
| `ThreadSanitizer: CHECK failed … personality` | 컨테이너의 seccomp가 주소 배치를 바꾸는 시스템 콜(`personality`)을 막음 | `compose.yaml`의 `security_opt` 줄이 있는지 확인 |

## 주의

`compose.yaml`은 ThreadSanitizer를 실행하려고 컨테이너의 seccomp 제한을 풉니다. 네트워크가 없는 이 실습 컨테이너에만 쓰고, 서비스를 운영하는 컨테이너에는 쓰지 않습니다. 파일 레이스 컨디션은 `work` 디렉터리의 연습용 파일로만 실습합니다.
