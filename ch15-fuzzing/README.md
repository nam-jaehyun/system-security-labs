# 15강 퍼징

실습용으로 작성한 작은 쿠폰 파일 파서를 libFuzzer로 퍼징합니다. 크래시를 일으킨 입력을 최소화하고, 같은 원인끼리 묶고, 수정한 파서와 비교한 다음 회귀 테스트로 남깁니다. 퍼징은 이 폴더에 든 파서에만 합니다.

## 필요한 것

- 1강에서 준비한 실습 VM. Docker가 없다면 `sudo apt-get install -y docker.io docker-compose-v2`로 설치하고 `docker` 그룹에 들어간 뒤 다시 로그인합니다. 이미지에 clang 18과 libFuzzer가 들어갑니다(처음 만들 때 몇 분 걸립니다).

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `Dockerfile`, `compose.yaml` | clang과 libFuzzer가 든 컨테이너 `lab`. 네트워크를 쓰지 않는다 |
| `Makefile` | 수정 전 퍼저(`fuzz-old`), 수정한 퍼저(`fuzz-new`), 커버리지 측정용(`cov-new`), 무작위 입력용(`blind`)을 빌드한다 |
| `src/coupon.h`, `src/coupon.c` | 쿠폰 파일의 형식과, 오류 세 개가 든 파서 |
| `src/coupon_fixed.c` | 수정한 파서 |
| `src/harness.c` | 퍼저가 만든 입력을 파서에 전달하는 하네스 |
| `src/blind.c` | 커버리지를 보지 않고 무작위 입력만 만드는 프로그램 |
| `seeds/` | 정상 쿠폰 파일 두 개 (시드) |
| `fuzz.sh` | 퍼저를 실행하는 다섯 가지 명령 |
| `triage.py`, `pick.py` | 크래시 파일을 발생 위치로 묶고, 묶음마다 하나씩 회귀 테스트로 복사한다 |
| `regress.sh`, `cover.sh` | 저장한 입력을 다시 실행하기, 커버리지 측정하기 |
| `run.sh` | 컨테이너 안에서 명령을 실행한다 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch15-fuzzing ~/ch15 && cd ~/ch15
docker compose up -d --build
./run.sh make
xxd seeds/spring.cpn
./run.sh bin/blind
./run.sh ./fuzz.sh first      # 시드 없이 첫 크래시까지
./run.sh ./fuzz.sh why        # 크래시 원인
xxd out/crash-*
./run.sh ./fuzz.sh small      # 크래시 입력 최소화
xxd out/small.cpn
./run.sh ./fuzz.sh collect    # 40초 동안 크래시를 모으고 분류
diff src/coupon.c src/coupon_fixed.c   # 수정 내용 확인
./run.sh python3 pick.py bin/fuzz-old more tests
./run.sh ./regress.sh bin/fuzz-old; ./run.sh ./regress.sh bin/fuzz-new
./run.sh ./fuzz.sh again      # 수정한 파서를 1분 더 퍼징
./run.sh ./cover.sh seeds; ./run.sh ./cover.sh corpus
docker compose down
cd ~ && rm -rf ~/ch15
```

크래시 파일의 수와 실행 횟수는 VM 성능에 따라 다릅니다. 묶음이 세 개 나오면 정상입니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `service "lab" is not running` | 이미지를 만드는 중이거나 실패함 | `docker compose up -d --build`를 다시 실행 |
| 묶음이 두 개만 나온다 | 40초 안에 이름 레코드의 오류를 찾지 못함 | `./run.sh ./fuzz.sh collect 120`을 실행 |
| `xxd: command not found` | VM에 xxd가 없음 | `sudo apt-get install -y xxd` |

## 주의

퍼징은 자신이 작성한 코드나 허가받은 코드에만 합니다. 다른 사람의 서버에 퍼징 입력을 보내지 않습니다. CPU를 오래 쓰므로 공용 서버에서는 실행하지 않습니다.
