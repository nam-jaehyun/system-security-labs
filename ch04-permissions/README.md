# 4강 파일 권한, ACL, Capabilities

하늘마켓의 파일 서버를 컨테이너로 실행하고, 사용자별 권한을 규칙대로 계산해 커널의 판정과 비교합니다. root 대신 Capability 하나로 80번 포트를 열고, 지나치게 넓은 권한을 찾아 고칩니다.

## 필요한 것

- 1강에서 준비한 실습 VM (Docker 포함). 이미지를 만들 때 패키지를 받으므로 인터넷이 필요합니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `compose.yaml`, `Dockerfile` | 외부 네트워크가 없는 컨테이너 `files` |
| `setup.sh` | 계정과 디렉터리, 점검에서 찾을 권한을 만든다 |
| `run.sh`, `lab/` | 실습 프로그램 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch04-permissions ~/ch04 && cd ~/ch04
docker compose up -d --build
./run.sh perm /srv/finance/sales.txt manager duri packer      # 사용자별 권한 확인
./run.sh perm /srv/finance/odd.txt manager duri
./run.sh umask
./run.sh dir plain                                            # 디렉터리 권한과 sticky bit
./run.sh dir sticky
./run.sh setgid
./run.sh acl give                                             # ACL로 한 사용자에게 읽기 권한 주기
./run.sh perm /srv/finance/sales.txt manager duri auditor packer
./run.sh acl mask                                             # chmod가 ACL mask에 미치는 영향
./run.sh perm /srv/finance/sales.txt manager duri auditor
./run.sh acl undo
./run.sh caps                                                 # Capability 하나로 80번 포트 열기
./run.sh decode 0000000000000400
./run.sh audit                                                # 찾고, 고치고, 다시 점검
./run.sh fix
./run.sh audit
docker compose down
cd ~ && rm -rf ~/ch04
```

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `caps`의 `[web]`이 80번 포트를 연다 | 컨테이너의 포트 설정이 다름 | `compose.yaml`의 `sysctls` 값(1024)을 확인한다 |
| `auditor`가 여전히 못 읽는다 | `acl mask`에서 mask가 `---`로 바뀜 | `./run.sh acl undo` 뒤에 `./run.sh acl give` |
| `audit`의 `found`가 5보다 크다 | ACL이 남아 있음 | `./run.sh acl undo` 뒤에 다시 `./run.sh audit` |
| `service "files" is not running` | 컨테이너가 실행되지 않음 | `docker compose up -d --build`를 다시 실행 |

## 주의

`setup.sh`는 일부러 넓은 권한을 만듭니다. VM이나 다른 서버에서 직접 실행하지 않습니다. `deploy.key`와 `config.ini`의 내용은 진짜 비밀이 아닙니다.
