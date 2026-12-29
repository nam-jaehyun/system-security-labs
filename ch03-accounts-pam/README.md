# 3강 리눅스 계정과 PAM

하늘마켓의 사무실 서버를 컨테이너로 띄우고, 퇴사한 직원이 쓸 수 있던 로그인 경로와 권한(비밀번호, sudo 규칙, 그룹)을 찾아 막습니다. 계정과 PAM 설정은 모두 컨테이너 안에서만 바꿉니다.

## 필요한 것

- 1강에서 준비한 실습 VM (Docker 포함). 이미지를 만들 때 패키지를 받으므로 인터넷이 필요합니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `compose.yaml`, `Dockerfile` | 외부 네트워크가 없는 컨테이너 `staff` |
| `setup.sh` | 직원 계정 넷과 서비스 계정 하나, 비밀번호, sudo 규칙을 만든다 |
| `pam-market` | 직원용 프로그램 market의 PAM 스택 |
| `run.sh`, `lab/` | 실습 프로그램과 인사 명단(`hr.csv`) |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch03-accounts-pam ~/ch03 && cd ~/ch03
docker compose up -d --build
./run.sh who                                  # 계정의 UID, 셸, 비밀번호 상태
./run.sh shadow                               # 같은 비밀번호, 다른 해시
cat pam-market
./run.sh login manager Tangerine-crate-42     # pamtester로 PAM 스택 시험
./run.sh login manager wrong
./run.sh stack faillock,nologin,sss           # PAM 스택의 판정 따라가기
./run.sh stack nologin,sss,unix,otp
./run.sh login packer wrong 4                 # 로그인 실패와 계정 잠금
./run.sh login packer Tangerine-crate-42
./run.sh lock show packer
./run.sh lock reset packer; ./run.sh login packer Tangerine-crate-42
./run.sh quality                              # 비밀번호 후보의 강도 검사
./run.sh sudoers                              # 지나치게 넓은 sudo 규칙 찾기
./run.sh sudofix
./run.sh sudoers
./run.sh stale                                # 인사 명단과 비교
./run.sh close olddev                         # 퇴사자 계정 비활성화
./run.sh close parttime
./run.sh acct olddev                          # account 단계만 시험
./run.sh acct manager
./run.sh stale                                # 남은 계정이 없는지 다시 비교
./run.sh orphan                               # UID 재사용 확인
docker compose down
cd ~ && rm -rf ~/ch03
```

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| 맞는 비밀번호인데 거절된다 | 앞에서 세 번 틀려 잠김 | `./run.sh lock reset 이름` |
| `service "staff" is not running` | 이미지 빌드가 실패했거나 컨테이너가 실행 중이 아님 | `docker compose ps -a`로 상태를 보고 `docker compose up -d --build`를 다시 실행해 오류 메시지를 확인 |
| `olddev`를 찾지 못한다 | `orphan`에서 이미 삭제함 | `docker compose down` 뒤에 다시 띄운다 |

## 주의

`setup.sh`의 비밀번호는 실습용입니다. 실제 서버에서 쓰지 않습니다. 이 스크립트를 VM이나 다른 서버에서 직접 실행하지 않습니다.
