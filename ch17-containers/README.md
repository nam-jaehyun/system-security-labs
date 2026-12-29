# 17강 컨테이너 격리

네임스페이스를 직접 만들고 메모리 한도를 넘겨 보며 컨테이너가 무엇으로 격리되는지 확인합니다. 이미지 레이어에 남은 파일을 찾고, 위험한 설정과 고친 설정을 비교한 뒤, rootless 컨테이너와 실행 중에 생긴 변화를 살펴봅니다.

## 필요한 것

- Ubuntu 24.04 LTS인 실습 VM, Docker와 Docker Compose
- rootless 컨테이너를 실행할 Podman, 프로그램 실행을 감시할 bpftrace

```bash
sudo apt-get update && sudo apt-get install -y docker.io docker-compose-v2 podman bpftrace
sudo usermod -aG docker $USER   # 다시 로그인한 뒤부터 적용됩니다. docker 그룹은 root와 같은 권한이므로 실습 VM에서만 추가합니다
```

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `ns.sh` | `unshare`로 호스트 이름, 프로세스, 네트워크가 분리된 환경을 만든다 |
| `nsdiff.sh` | 호스트와 컨테이너의 네임스페이스 번호를 비교한다 |
| `limits.sh` | 메모리 한도가 있는 컨테이너에서 메모리를 늘려 본다 |
| `app/`, `compose.yaml` | 하늘마켓 주문 서비스와 권한을 줄인 설정 |
| `old/` | 위험한 설정의 이미지와 컨테이너. `deploy-token`은 진짜 토큰이 아니라 연습용 문자열이다 |
| `layers.py` | 이미지의 레이어마다 들어 있는 파일을 찾는다 |
| `check.py` | 컨테이너의 위험한 설정을 찾는다(읽기만 한다) |
| `inside.sh` | 컨테이너 안에서 자신의 권한을 확인한다 |
| `watch.sh` | 컨테이너 안에서 새로 실행된 프로그램을 `watch.txt`에 기록한다 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch17-containers ~/ch17 && cd ~/ch17

sudo ./ns.sh                                   # 네임스페이스 직접 만들기
docker compose up -d --build
sudo ./nsdiff.sh order                         # 호스트와 컨테이너 비교
./limits.sh                                    # cgroup의 메모리 한도

docker compose -f old/compose.yaml create --build   # 만들기만 하고 실행하지 않는다
python3 layers.py order:old deploy-token       # 지운 파일이 레이어에 남아 있다
python3 layers.py order:new deploy-token
python3 check.py order-old                     # 위험한 설정
python3 check.py order

docker run --rm alpine:3.22 grep CapEff /proc/self/status
capsh --decode=00000000a80425fb
docker exec -i order sh < inside.sh
docker exec order wget -qO- http://127.0.0.1:8000/order/17

podman run -d --name box docker.io/library/alpine:3.22 sleep 300   # root 권한 없이 실행
podman exec box id
ps -C sleep -o user,uid,args
podman exec box cat /proc/self/uid_map
podman unshare grep -c . /etc/shadow           # 호스트의 파일은 읽지 못한다

sudo ./watch.sh order 30                       # "준비 완료"가 나오면 30초 안에 다음 명령을 실행한다
docker exec order wget -qO- http://127.0.0.1:8000/health
docker exec order sh -c id
cat watch.txt                                  # 감시하는 중에도 읽을 수 있다

docker run -d --name loose python:3.13-alpine sleep 60
docker exec loose sh -c "echo hi > /usr/local/bin/extra; rm /etc/motd"
docker diff order; docker diff loose           # 이미지와 달라진 것

podman rm -f -t 0 box; docker rm -f loose
docker compose down --rmi all                  # 컨테이너와 이미지를 함께 지운다
docker compose -f old/compose.yaml down --rmi all
cd ~ && rm -rf ~/ch17
```

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `permission denied … docker.sock` | `docker` 그룹에 없거나 다시 로그인하지 않음 | `sudo usermod -aG docker $USER` 뒤에 다시 로그인 |
| `unshare: … Operation not permitted` | `sudo` 없이 실행함. 이 네임스페이스들을 만드는 데 root 권한이 필요하다 | `sudo ./ns.sh` |
| `watch.txt`에 `감시 시작`만 있다 | 감시하는 30초가 지난 뒤에 명령을 실행함 | `watch.sh`를 다시 실행하고 30초 안에 명령을 실행 |
| `nsdiff.sh`의 `time`이 `same`이다 | Docker 29.5부터 time 네임스페이스도 나눈다 | 이전 버전에서는 정상이다 |
| `watch.txt`에 `/proc/self/fd/6`이 없다 | `docker exec`를 처리하는 runc의 기록이며, 버전에 따라 나오지 않는다 | 나머지 줄이 같으면 정상이다 |
| `limits.sh`가 다른 값에서 끝난다 | 파이썬이 쓰는 메모리도 한도에 포함된다 | 한도인 64MiB 아래에서 끝나면 정상이다 |
| 네임스페이스 번호가 슬라이드와 다르다 | 만들 때마다 새로 붙는 번호 | 같은지 다른지만 본다 |

## 주의

`old/compose.yaml`은 점검 연습용으로 만든 위험한 설정입니다. **만들기(create)만 하고 실행하지 않습니다.** 다른 서버에서 쓰지 않습니다. Podman을 이 실습 때문에 설치했다면 `sudo apt-get purge -y podman`으로 지울 수 있습니다.
