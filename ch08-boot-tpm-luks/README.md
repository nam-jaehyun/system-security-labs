# 8강 Secure Boot, TPM, 디스크 암호화

소프트웨어로 만든 TPM(swtpm)이 든 연습용 컴퓨터에서 부트로더의 서명을 확인하고, 부팅 구성 요소를 측정해 PCR을 확장(Extend)합니다. 그 값에 디스크의 키를 봉인하고, 파일로 만든 LUKS 볼륨을 열어 봅니다. 구성 요소가 바뀌면 TPM이 키를 내주지 않으므로 복구 키로 엽니다.

## 필요한 것

- 1강에서 준비한 실습 VM과 Docker, `cryptsetup`(없으면 `sudo apt-get install -y cryptsetup`)
- 실제 TPM이나 UEFI는 없어도 됩니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `compose.yaml`, `Dockerfile` | swtpm과 tpm2-tools가 든 연습용 컴퓨터(pc) |
| `parts/` | 부팅 구성 요소 대신 쓰는 텍스트 파일 다섯 개와, 커널 명령줄을 바꾼 `cmdline.changed` |
| `tools/sign.sh` | 부트로더에 서명하고 dbx와 db로 확인한다 |
| `tools/boot.sh`, `tools/power.sh` | 구성 요소를 차례로 측정하며 부팅을 재현한다, 전원을 껐다 켠다 |
| `tools/pcr.sh`, `tools/calc.py` | PCR 값 보기, 같은 값을 직접 계산하기 |
| `tools/seal.sh`, `tools/unseal.sh` | 키를 TPM에 봉인하고 꺼낸다 |
| `disk.sh` | 파일 하나(`work/disk.img`)를 LUKS 디스크로 만들고 연다 |
| `look.sh` | 실습 VM의 부팅 방식, TPM, 암호화 상태를 확인한다 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch08-boot-tpm-luks ~/ch08 && cd ~/ch08
./look.sh
docker compose up -d --build
docker compose exec pc sign.sh             # 부트로더 네 개의 서명 확인
docker compose exec pc boot.sh             # 구성 요소 측정
docker compose exec pc pcr.sh
docker compose exec pc calc.py
docker compose exec pc boot.sh changed     # 커널 명령줄을 바꿔 부팅
docker compose exec pc pcr.sh
docker compose exec pc boot.sh > /dev/null; docker compose exec pc seal.sh
sudo ./disk.sh make
sudo cryptsetup luksDump work/disk.img
sudo ./disk.sh tpm                         # TPM에 봉인한 키로 열기
sudo ./disk.sh close
docker compose exec pc boot.sh changed
sudo ./disk.sh tpm                         # 거절된다
sudo ./disk.sh recovery                    # 복구 키로 열기
sudo ./disk.sh close
sudo ./disk.sh break                       # 헤더를 지운다(연습용 파일만)
sudo ./disk.sh recovery
sudo ./disk.sh restore
sudo ./disk.sh recovery
sudo ./disk.sh close
docker compose down
cd ~ && sudo rm -rf ~/ch08
```

키와 복구 키는 만들 때마다 다릅니다. PCR 값은 구성 요소가 같으면 슬라이드와 같습니다. 실제 dbx에는 서명 부분을 빼고 계산한 Authenticode 해시를 등록하지만, `sign.sh`는 간단히 파일 전체의 SHA-256을 씁니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `Device ch08-orders already exists` | 닫지 않고 다시 열었다 | `sudo ./disk.sh close` |
| `TPM이 거절했다: a policy check failed` | 바뀐 구성으로 부팅했다 | `docker compose exec pc boot.sh`로 다시 부팅한 뒤 연다 |
| `봉인한 파일을 불러오지 못했다` | `docker compose down`으로 컨테이너를 지워 TPM이 새로 만들어졌다 | `boot.sh`, `seal.sh`, `sudo ./disk.sh make`를 차례로 다시 실행한다 |
| `Not enough available memory to open a keyslot` | 남은 메모리가 부족하다 | 다른 컨테이너를 종료한다 |

## 주의

`disk.sh`는 `work/disk.img` 파일만 다룹니다. `cryptsetup luksFormat`에 실제 디스크의 이름을 넣으면 들어 있던 데이터를 되찾을 수 없습니다.
