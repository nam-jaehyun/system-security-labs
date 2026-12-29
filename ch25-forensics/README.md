# 25강 디스크와 메모리 포렌식

창고에서 주운 USB로 회원 명단이 나갔는지, 창고 PC와 USB의 디스크 이미지를 분석해 답합니다. 디스크에서 읽을 수 없는 내용을 메모리 덤프에서 찾는 연습도 합니다. **이미지와 회원 명단은 모두 실습용으로 만든 가상 데이터입니다.**

## 필요한 것

- Ubuntu 24.04 실습 VM, Docker와 Docker Compose, 관리자 권한(준비와 정리에만)
- `sudo apt-get install -y mtools`

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `mkimage.sh` | 실습용 이미지 `images/pc.img`(ext4)와 `images/usb.img`(FAT)를 만든다 |
| `compose.yaml`, `lab/`, `f.sh` | 네트워크 없는 분석 컨테이너(Sleuth Kit, gdb)와, 그 안에서 명령을 실행하는 스크립트. 이미지는 읽기 전용으로 연결된다 |
| `merge.py` | 두 이미지의 파일 시각과 장치 로그를 한국 시각으로 맞춰 한 표로 합친다 |
| `note.py` | 메모리 덤프 실습용. 암호화된 메모를 복호화해 메모리에만 둔다 |
| `report-template.md` | 보고서 양식 |

## 실행 순서

```bash
sudo apt-get update && sudo apt-get install -y mtools
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch25-forensics ~/ch25 && cd ~/ch25 && mkdir -p out
sudo ./mkimage.sh
docker compose up -d --build
sha256sum images/*.img | tee evidence.txt
./f.sh touch images/x                                   # 막힌다
./f.sh fls -r -p images/pc.img
./f.sh istat images/pc.img 19
./f.sh sh -c "fls -r -m /pc images/pc.img > out/pc.body"
./f.sh mactime -b out/pc.body -d -z Asia/Seoul
./f.sh istat images/pc.img 20
./f.sh sh -c "icat images/pc.img 20 | file -"
./f.sh icat images/pc.img 22
./f.sh fls images/usb.img
./f.sh sh -c "icat images/usb.img 5 > out/found.bin; icat images/pc.img 20 > out/photo.bin"
./f.sh sha256sum out/found.bin out/photo.bin
./f.sh unzip -l out/found.bin
./f.sh unzip -p out/found.bin members.csv | wc -l
./f.sh sh -c "fls -z UTC -m /usb images/usb.img > out/wrong.body"
./f.sh sh -c "fls -z Asia/Seoul -m /usb images/usb.img > out/usb.body"
for b in wrong usb; do ./f.sh mactime -b out/$b.body -d -z Asia/Seoul 2>/dev/null | grep "16:20.*hotos"; done
./f.sh sh -c "icat images/pc.img 21 > out/syslog; head -1 out/syslog"
./f.sh python3 merge.py 20:00
./f.sh python3 note.py make; docker compose exec -d lab python3 note.py open
./f.sh strings out/memo.enc | grep -c dock              # 0
./f.sh sh -c "gcore -o out/note \$(pgrep -o -x python3) > /dev/null 2>&1"
./f.sh sh -c "strings out/note.* | grep dock.*20:30 | sort -u"
sha256sum -c evidence.txt
cp report-template.md report.md                         # 양식에 결과를 적는다
mkdir -p ~/report25 && mv report.md evidence.txt ~/report25/
docker compose down
sudo losetup -j images/pc.img | wc -l                   # 0
cd ~ && sudo rm -rf ~/ch25
```

이미지의 해시와 초 미만의 시각은 만들 때마다 다릅니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `mformat: command not found` | mtools가 없음 | `sudo apt-get install -y mtools` |
| `Could not get lock /var/lib/dpkg/…` | 우분투의 자동 업데이트가 실행 중 | 몇 분 뒤에 다시 설치 |
| `mount: … failed to setup loop device` | 관리자 권한이 없음 | `sudo ./mkimage.sh` |
| 메모리 덤프에서 문자열이 나오지 않는다 | `note.py open`이 끝남(10분) | `open`부터 다시 실행 |
| `images/pc.img: FAILED` | 이미지를 다시 만들었거나 바뀌었음 | 다시 만들고 해시 기록부터 다시 한다 |

## 주의

- 다른 사람의 기기나 저장 장치를 허가 없이 분석하지 않습니다. 회사의 기기라도 분석 범위를 먼저 정합니다.
- 실제 메모리 덤프에는 비밀번호와 개인정보가 평문으로 들어 있을 수 있습니다. 저장소나 메신저에 올리지 않습니다.
