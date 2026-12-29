# 18강 가상화와 클라우드 호스트

가상 머신에 연결된 장치를 세어 줄이고, QEMU 프로세스의 권한을 줄입니다. CPU 취약점의 상태를 확인하고, 기밀 컴퓨팅의 원격 증명(Remote Attestation)이 무엇을 검증하는지 작은 프로그램으로 따라갑니다.

## 필요한 것

- Ubuntu 24.04 LTS인 실습 VM, Docker와 Docker Compose. QEMU는 컨테이너 안에 설치되므로 따로 설치하지 않습니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `lab/Dockerfile`, `compose.yaml` | QEMU와 컴파일러가 든 실습 컨테이너(네트워크 없음) |
| `devices.py` | 실습 VM에 연결된 PCI 장치. 서버에 필요한 것과 확인할 것으로 나눈다 |
| `vm/*.args`, `count.py` | VM 설정 세 가지와, 설정별 가상 장치 수 |
| `confine.sh` | QEMU 프로세스의 사용자, Capability, seccomp 필터 |
| `vuln.py` | 커널이 보고하는 CPU 취약점별 상태 |
| `cache.c` | 캐시에 있는 값과 없는 값을 읽는 시간. 이 프로그램의 배열만 읽는다 |
| `attest.py` | 원격 증명의 흐름. 실제 CPU 대신 파이썬 객체가 서명한다 |
| `hostcheck.py` | 호스트(가상 머신을 실행하는 서버)의 설정을 기준과 비교한다 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch18-virtualization ~/ch18 && cd ~/ch18
docker compose up -d --build                    # QEMU를 받으므로 몇 분 걸린다

systemd-detect-virt; lscpu | grep -E "Hypervisor|Virtualization"
python3 devices.py
docker compose exec lab python3 count.py vm/old.args vm/new.args vm/micro.args
docker compose exec lab python3 count.py -v vm/micro.args
docker compose exec lab ./confine.sh

python3 vuln.py
docker compose exec lab sh -c "gcc -O1 -o /tmp/cache cache.c && /tmp/cache && /tmp/cache"
docker compose exec lab python3 attest.py

python3 hostcheck.py
old=$(cat /sys/module/kvm_intel/parameters/nested)   # 처음 값을 저장한다
sudo modprobe -r kvm_intel && sudo modprobe kvm_intel nested=0; python3 hostcheck.py
sudo modprobe -r kvm_intel && sudo modprobe kvm_intel nested=$old; cat /sys/module/kvm_intel/parameters/nested   # 처음 값으로 복원

docker compose down
cd ~ && rm -rf ~/ch18
```

장치의 이름과 개수, CPU 취약점의 상태는 호스트와 CPU에 따라 다릅니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `nested`가 `(없음)`으로 나온다 | KVM 모듈이 없음(VM에 VT-x가 노출되지 않은 경우 등) | 정상이다. 중첩 가상화 단계는 건너뛴다 |
| `Module kvm_intel not found` | 커널에 `kvm_intel` 모듈이 없음 | 중첩 가상화 단계는 건너뛴다 |
| `could not insert 'kvm_intel'` | AMD CPU이거나 가상화 기능이 없음 | AMD라면 `kvm_amd`로 바꾼다 |
| `Module kvm_intel is in use` | VM 안에서 다른 가상 머신이 실행 중 | 그 가상 머신을 끈 뒤 다시 실행한다 |
| `cache.c`의 두 값이 비슷하다 | CPU나 가상 머신에 따라 다름 | 몇 번 더 실행한다 |

## 주의

`attest.py`는 흐름을 보여 주는 모형입니다. 실제 서비스의 원격 증명에 쓰지 않습니다. `modprobe`로 바꾼 값은 VM을 재부팅하면 기본값으로 돌아가지만, 실습 끝에 복원 명령을 꼭 실행합니다. 처음 값은 셸 변수 `old`에 저장되므로 같은 터미널에서 이어서 실행합니다.
