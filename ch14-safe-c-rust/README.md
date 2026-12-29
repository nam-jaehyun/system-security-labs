# 14강 안전한 C와 Rust

같은 실수를 C와 Rust로 작성해 언제, 무엇이 알려 주는지 비교합니다. 배열 범위를 벗어난 읽기, 해제 후 사용(Use After Free), 두 스레드의 데이터 레이스를 차례로 보고, 마지막에는 C 프로그램에서 수량을 읽는 함수 하나만 Rust로 바꿔 같은 테스트를 실행합니다.

## 필요한 것

- 1강에서 준비한 실습 VM. Docker가 없다면 `sudo apt-get install -y docker.io docker-compose-v2`로 설치하고 `docker` 그룹에 들어간 뒤 다시 로그인합니다. 이미지에 rustc와 gcc 14가 들어갑니다(약 1GB).

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `Dockerfile`, `compose.yaml` | rustc와 gcc가 든 컨테이너 `lab`. 네트워크를 쓰지 않는다 |
| `Makefile` | 예제를 빌드한다. `HARD`가 배포용 보호 옵션이다 |
| `c/bounds.c`, `rust/bounds.rs` | 원소가 네 개인 배열에서 인덱스 5 읽기 |
| `c/moved.c`, `rust/moved.rs` | 해제한 주문을 다시 읽기 |
| `rust/borrow.rs`, `rust/race.rs`, `rust/race_ok.rs` | 참조하는 동안 `Vec`에 원소 추가하기, 두 스레드가 함께 줄이는 재고 |
| `rust/total.rs`, `rust/sealed.rs` | 정수 오버플로, `unsafe`를 금지한 파일 |
| `move/` | 수량을 읽는 함수의 C 버전과 Rust 버전, 두 버전에 함께 쓰는 테스트 |
| `run.sh` | 컨테이너 안에서 명령을 실행한다 |

`rust/moved.rs`, `rust/borrow.rs`, `rust/race.rs`, `rust/sealed.rs`는 일부러 컴파일 오류가 나게 작성했습니다.

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch14-safe-c-rust ~/ch14 && cd ~/ch14
docker compose up -d --build
./run.sh make
./run.sh bin/bounds-c 5; ./run.sh bin/bounds-asan 5; ./run.sh bin/bounds-rs 5
./run.sh bin/moved-c
./run.sh gcc -Wall -Wextra -c -o /dev/null c/moved.c
./run.sh gcc -O2 -Wall -c -o /dev/null c/moved.c
./run.sh rustc rust/moved.rs       # 컴파일 오류가 나오면 정상이다
./run.sh rustc rust/borrow.rs
./run.sh rustc rust/race.rs; ./run.sh bin/race_ok
./run.sh bin/total-debug 120000 18000; ./run.sh bin/total-release 120000 18000
./run.sh rustc rust/sealed.rs
grep -n "unsafe {" move/parse.rs
./run.sh bin/qty-c; ./run.sh bin/qty-rust
docker compose down
cd ~ && rm -rf ~/ch14
```

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `service "lab" is not running` | 이미지를 만드는 중이거나 실패함 | `docker compose up -d --build`를 다시 실행 |
| 오류 메시지의 줄 번호나 문장이 다르다 | rustc 버전이 다름 | 오류 코드(E0382 등)가 같으면 된다 |
| `error: usage of an unsafe block` | `unsafe`를 일부러 금지한 파일 | 정상이다 |

## 주의

모두 실습 컨테이너 안에서만 실행하는 짧은 예제입니다. `bin/bounds-c`가 출력하는 값은 정의되지 않은 동작의 결과라 실행할 때마다 달라질 수 있습니다.
