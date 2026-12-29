# 19강 서버 보안 설정 자동화

기준에 맞지 않는 서버 두 대를 점검하고, 설정을 코드로 적어 한 번에 맞춥니다. 누군가 손으로 바꾼 설정(드리프트)을 찾아내고, 예외를 이유와 함께 적고, 설정을 미리 적용한 Golden Image를 만듭니다.

## 필요한 것

- Ubuntu 24.04 LTS인 실습 VM, Docker와 Docker Compose. Ansible은 컨테이너 안에 설치되므로 따로 설치하지 않습니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `compose.yaml` | 관리 컨테이너 `control`과 서버 `web1`, `web2`. 외부와 연결되지 않은 네트워크. `old`와 `golden`은 이미지를 점검할 때만 쓴다 |
| `target/Dockerfile` | 급히 만든 서버. 여덟 가지 기준을 하나도 지키지 않는다 |
| `audit.py`, `audit.sh` | 여덟 가지 기준을 지키는지 점검한다(고치지 않는다) |
| `site/` | Ansible 설정, 서버 목록(Inventory), Role `base`(Task, 기준값, 템플릿, Handler) |
| `a.sh` | 관리 컨테이너에서 `ansible-playbook`을 실행하고 출력을 짧게 줄인다 |
| `Dockerfile.golden` | 빌드할 때 같은 Role을 실행해 Golden Image를 만든다. 호스트 키는 남기지 않는다 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch19-hardening-automation ~/ch19 && cd ~/ch19
docker compose up -d --build                  # 처음에는 몇 분 걸린다
docker compose exec -T control ansible all -m ping | grep SUCCESS

./audit.sh                                    # 0/8
./a.sh harden.yml --check --diff --limit web1 # 실제로 바꾸지 않고 변경될 내용만 본다
./a.sh harden.yml
./audit.sh                                    # 7/8. telnet이 남아 있다

docker compose exec -T web1 dpkg -S /usr/bin/inetutils-telnet
mkdir -p site/group_vars site/host_vars
echo "drop_packages: [telnet, inetutils-telnet, ftp]" > site/group_vars/all.yml
./a.sh harden.yml; ./audit.sh                 # 8/8
./a.sh harden.yml | tail -3                   # changed=0

# 누군가 web2를 손으로 바꾼다
docker compose exec -T web2 sed -i "s/MaxAuthTries 4/MaxAuthTries 20/" /etc/ssh/sshd_config.d/00-market.conf
docker compose exec -T web2 chmod 666 /opt/market/app.conf
./a.sh harden.yml --check --diff              # 드리프트 찾기
./a.sh harden.yml | tail -3

# 예외 적기
echo "ssh_max_tries: 6   # 배포 도구 때문에, 2027-03-31까지, 운영팀" > site/host_vars/web2.yml
./a.sh harden.yml | tail -3; ./audit.sh
rm site/host_vars/web2.yml

# Golden Image 빌드와 점검
docker compose build golden
docker compose --progress quiet run --rm old              # 기본 이미지: 0/8
docker compose --progress quiet run --rm golden           # Golden Image: 8/8
docker compose --progress quiet run --rm golden ls -m /etc/ssh   # ssh_host_로 시작하는 호스트 키가 없다

docker compose down -v
# 빌드한 이미지까지 지우려면: docker rmi ch19-control ch19-target market-golden
cd ~ && rm -rf ~/ch19
```

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `UNREACHABLE! … Connection refused` | 서버의 sshd가 아직 시작되지 않음 | 몇 초 뒤에 다시 실행한다 |
| `Permission denied (publickey)` | 서버에 등록된 공개 키가 현재 키와 다름 | `docker compose down -v` 뒤에 다시 시작한다 |
| `service "control" is not running` | 폴더가 다르거나 컨테이너가 꺼져 있음 | `~/ch19`에서 `docker compose up -d` |
| 컨테이너를 다시 만든 뒤 `0/8` | 새 컨테이너는 원래 이미지에서 시작한다 | 정상 동작이다. `harden.yml`을 다시 실행한다 |

## 주의

기준 여덟 가지는 이 실습을 위해 정한 것입니다. 실제 서버에는 CIS 벤치마크 같은 문서를 읽고 서버의 역할에 맞는 항목을 고릅니다. `host_key_checking = False`는 컨테이너를 다시 만들 때마다 호스트 키가 바뀌는 실습 환경에서만 씁니다.

이미지에는 SSH 호스트 키를 넣지 않습니다. 키가 들어 있으면 그 이미지로 켠 서버가 모두 같은 키를 쓰게 됩니다. 이 실습의 컨테이너는 처음 켤 때 `ssh-keygen -A`로 키를 만듭니다.
