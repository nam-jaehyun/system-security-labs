# 10강 스택 오버플로와 방어

상품 이름이 버퍼보다 길면 바로 뒤에 저장된 가격이 바뀌는 것(버퍼 오버플로)을 확인합니다. 같은 소스를 컴파일 옵션만 바꿔 빌드해 보호 기법마다 무엇을 탐지하는지 비교하고, 마지막에 원인을 고쳐 경계값을 테스트합니다.

## 필요한 것

- 1강에서 준비한 실습 VM과 Docker (x86-64). 출력은 gcc 13.3 기준입니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `src/price.c` | 고치기 전. 이름의 길이를 확인하지 않고 복사한다 |
| `src/price_new.c` | 고친 뒤. 크기를 함께 전달하고, 다 들어가지 않으면 거절한다 |
| `src/loop.c` | Off-by-one: 배열의 끝을 하나 넘는 반복문 |
| `src/warn.c` | 컴파일러 경고가 찾는 오류 세 가지 |
| `tools/build.sh` | `price.c`를 카나리 없음, 카나리, FORTIFY, AddressSanitizer로 빌드하고 나머지 프로그램도 빌드한다 |
| `tools/run.sh` | 프로그램을 실행하고 종료 코드와 뜻을 보여 준다. `@64`는 n을 64개 입력하라는 뜻이다 |
| `tools/canary.sh`, `tools/matrix.sh` | 카나리 명령어 찾기, 보호 기법별 탐지 결과 비교 |
| `tools/warn.sh`, `tools/test.sh` | 컴파일러 경고 보기(파일 이름을 주면 그 파일을 확인), 경계값 테스트 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch10-stack ~/ch10 && cd ~/ch10
docker compose up -d --build
docker compose exec dev run.sh price-canary gyul
docker compose exec dev run.sh price-canary mandarins   # 가격이 바뀐다
docker compose exec dev run.sh price-none @64           # 카나리가 없을 때
docker compose exec dev run.sh price-canary @64         # 카나리가 있을 때
docker compose exec dev canary.sh
docker compose exec dev run.sh price-fortify mandarins
docker compose exec dev run.sh price-asan @64
docker compose exec dev matrix.sh
docker compose exec dev warn.sh
docker compose exec dev warn.sh price.c                 # 경고가 나오지 않는다
docker compose exec dev run.sh loop
docker compose exec dev run.sh loop-san
docker compose exec dev run.sh price-new mandarins
docker compose exec dev test.sh
docker compose down
cd ~ && rm -rf ~/ch10
```

`loop`의 결과는 배열 바로 뒤의 메모리에 있던 값에 따라 실행할 때마다 다를 수 있습니다. 올바른 합계는 37입니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `run.sh`가 `exit 127`로 끝난다 | 아직 빌드하는 중이거나 이름이 틀림 | `docker compose exec dev ls`로 프로그램이 있는지 확인하고 다시 실행한다 |
| `service "dev" is not running` | 컨테이너를 실행하지 않았거나 이미 내림 | `~/ch10`에서 `docker compose up -d`를 실행한다 |
| 오버플로 뒤의 값이 슬라이드와 다르다 | 컴파일러의 버전이나 메모리 배치가 다름 | 종료됐는지, 어느 도구가 탐지했는지를 비교한다 |

## 주의

이 실습은 버퍼 오버플로를 탐지하고 고치는 데까지만 다룹니다. 허락받지 않은 다른 프로그램에 긴 문자열을 입력하지 않습니다.
