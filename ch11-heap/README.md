# 11강 힙 오류와 Use After Free

장바구니를 비운 hana의 화면에 duri의 장바구니가 나오는 이유를 찾습니다. 해제한 메모리를 다시 쓰는 오류(Use After Free), 이중 해제(Double Free), 1바이트 힙 오버플로, 메모리 누수를 AddressSanitizer와 Valgrind로 찾고, 소유자를 하나로 정해 장바구니를 고칩니다.

## 필요한 것

- 1강에서 준비한 실습 VM과 Docker (x86-64). 출력은 gcc 13.3, glibc 2.39, Valgrind 3.22 기준입니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `src/chunks.c` | malloc이 할당하는 청크의 크기와 위치, 해제한 청크를 재사용하는 모습 |
| `src/cart.c`, `src/cart_new.c` | 비운 뒤에도 예전 주소로 화면을 출력하는 장바구니와, 소유권을 정해 고친 버전 |
| `src/twice.c` | 저장에 실패하면 버퍼를 두 번 해제한다 |
| `src/short.c` | NUL 문자의 크기를 빼고 할당한다 |
| `src/grow.c` | `realloc`으로 목록을 늘린 뒤에 예전 주소를 쓴다 |
| `src/leak.c` | 할당한 메모리를 해제하지 않는다 |
| `tools/run.sh`, `tools/vg.sh` | 프로그램을 실행하고 보고서를 줄여 보기(일반 빌드, Sanitizer 빌드, Valgrind) |
| `tools/warn.sh`, `tools/matrix.sh` | 컴파일 경고 모으기, 도구별 탐지 결과 비교 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch11-heap ~/ch11 && cd ~/ch11
docker compose up -d --build
docker compose exec dev chunks
docker compose exec dev run.sh cart           # hana의 화면에 duri가 나온다
docker compose exec dev run.sh cart-asan
docker compose exec dev vg.sh cart
docker compose exec dev run.sh twice
docker compose exec dev run.sh twice-asan
docker compose exec dev run.sh short
docker compose exec dev run.sh short-asan
docker compose exec dev run.sh grow
docker compose exec dev run.sh grow-asan
docker compose exec dev vg.sh leak
docker compose exec dev warn.sh
docker compose exec dev matrix.sh
docker compose exec dev run.sh cart_new-asan
docker compose down
cd ~ && rm -rf ~/ch11
```

해제한 메모리에서 읽은 값은 실행할 때마다 다를 수 있습니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `exit 127` | 프로그램을 컴파일하는 중이거나 이름이 틀림 | 잠시 뒤 다시 실행하거나, `docker compose exec dev ls`로 이름을 확인한다 |
| Valgrind가 `Illegal instruction`으로 끝난다 | Valgrind가 CPU의 새 명령을 지원하지 않는 버전 | 컨테이너의 Valgrind를 갱신한다 |
| `vg.sh`가 `exit 1`만 출력한다 | Sanitizer 빌드(`-asan`)를 넣었다. 두 도구는 함께 쓸 수 없다 | 이름에 `-asan`이 없는 일반 빌드를 넣는다 |

## 주의

이 실습은 오류를 찾고 고치는 데까지만 다룹니다. 메모리에 다른 사람의 데이터가 남아 있을 수 있으니 코어 파일과 도구의 보고서를 외부에 그대로 올리지 않습니다.
