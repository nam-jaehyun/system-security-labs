# 9강 메모리 구조와 어셈블리 읽기

작은 C 프로그램의 변수와 함수가 메모리의 어느 영역에 놓이는지 확인하고, 컴파일러가 만든 어셈블리와 함수 호출 과정을 디버거로 읽습니다. 공격 코드는 다루지 않습니다. `crash`는 NULL을 확인하지 않아 비정상 종료하는 프로그램입니다.

## 필요한 것

- 1강에서 준비한 실습 VM과 Docker (x86-64). 어셈블리는 gcc 13.3 기준입니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `compose.yaml`, `Dockerfile` | gcc, gdb, objdump가 든 실습 컨테이너(dev) |
| `src/where.c` | 변수와 함수의 주소, 메모리 영역의 이름과 권한을 보여 준다 |
| `src/order.c` | 주문 금액 계산. 곱셈, 조건문, 반복문이 하나씩 들어 있다 |
| `src/layout.c` | 구조체의 메모리 배치와 패딩 |
| `src/crash.c` | 없는 상품을 찾으면 비정상 종료하는 프로그램 |
| `src/wipe.c` | 최적화하면 비밀번호를 지우는 memset이 사라지는 예 |
| `gdb/` | 디버거에서 차례로 실행할 명령 |
| `tools/asm.sh`, `tools/dbg.sh` | 함수 하나의 어셈블리 보기, 디버거 명령 실행하기 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch09-memory-asm ~/ch09 && cd ~/ch09
docker compose up -d --build
docker compose exec dev where                 # 두 번 실행해 주소를 비교한다
docker compose exec dev asm.sh order total    # total 함수 읽기
docker compose exec dev dbg.sh order args     # 인자가 든 레지스터
docker compose exec dev dbg.sh order frame    # 스택 프레임과 복귀 주소
docker compose exec dev asm.sh order day      # 반복문
docker compose exec dev asm.sh order-O2 total # 최적화한 total
docker compose exec dev asm.sh wipe check     # 사라진 memset
docker compose exec dev asm.sh wipe-safe check
docker compose exec dev dbg.sh layout layout  # 구조체와 바이트 순서
docker compose exec dev crash
docker compose exec dev dbg.sh crash crash    # 비정상 종료한 위치 찾기
sed -i "s/sum < 50000/sum < 30000/" src/order.c   # 무료 배송 기준을 3만 원으로 바꾼다
docker compose exec dev build.sh              # 소스를 고친 뒤에는 다시 컴파일한다
docker compose exec dev asm.sh order total | grep cmp
docker compose down
cd ~ && rm -rf ~/ch09
```

디버거를 직접 써 보려면 `docker compose exec dev gdb -x /gdb/init.gdb order`로 들어가 `break total`, `run`, `info registers`, `continue`, `quit`을 차례로 입력해 봅니다. 주소는 실행할 때마다 다릅니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `where: executable file not found` | 아직 컴파일하는 중 | 2~3초 뒤 다시 실행 |
| `No symbol table is loaded` | `-g` 없이 컴파일했거나 gdb에 파일을 지정하지 않음 | `-g`로 컴파일하고 파일 이름을 준다 |
| 어셈블리가 슬라이드와 조금 다르다 | gcc의 버전이 다름 | 명령어가 하는 일이 같은지 비교한다 |

## 주의

디버거로 다른 사람의 프로세스를 읽지 않습니다. 메모리에는 비밀번호와 키가 들어 있을 수 있습니다.
