# 23강 정적 분석

의심스러운 프로그램을 실행하지 않고 분석해, 무슨 일을 하고 언제 동작하는지 알아냅니다. 결과는 YARA 규칙과 침해 지표(IoC) 목록으로 정리합니다. **분석할 파일은 이 실습을 위해 직접 만든 무해한 프로그램입니다.** 실제 악성코드는 들어 있지 않습니다.

## 필요한 것

- Ubuntu 24.04 실습 VM (x86-64), Docker와 Docker Compose
- 이미지는 처음 실행할 때 만듭니다(YARA-X 1.25.0, binutils, pyelftools, capstone). 몇 분 걸립니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `compose.yaml`, `a.sh` | 네트워크가 없는 분석 컨테이너와, 그 안에서 명령을 실행하는 스크립트 |
| `lab/src/` | 분석할 파일의 원본 코드. 분석을 마친 뒤에 열어 비교한다 |
| `lab/sections.py` | 섹션별 크기와 엔트로피 |
| `lab/words.py`, `lab/imports.py` | 문자열을 네 종류로 분류, 가져온 함수(Import)의 설명 |
| `lab/xref.py` | 문자열이나 함수를 참조하는 코드를 찾아 앞뒤 코드를 보여 준다 (상호 참조) |
| `rules_loose.yar`, `rules.yar` | 느슨한 규칙과 개선한 규칙 |
| `ioc.csv`, `lab/ioc.py` | 침해 지표 목록, 파일에 있는지 확인해 신뢰도, 만료일, TLP, 출처와 함께 출력하는 스크립트 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch23-static-analysis ~/ch23 && cd ~/ch23
docker compose up -d --build
./a.sh ls samples
./a.sh sh -c "cd samples; file *"
./a.sh head -c 16 samples/invoice.pdf | xxd
./a.sh sh -c "cd samples; sha256sum coupon_helper invoice.pdf coupon_new"
./a.sh readelf -hW samples/coupon_helper
./a.sh python3 sections.py samples/coupon_helper samples/setup
./a.sh python3 words.py samples/coupon_helper
./a.sh python3 imports.py samples/coupon_helper
./a.sh python3 xref.py samples/coupon_helper "usage" 9 2
./a.sh python3 xref.py samples/coupon_helper "10% off" 0 11
./a.sh python3 xref.py samples/coupon_helper gethostname 0 9
./a.sh yr scan rules_loose.yar samples
./a.sh sh -c "yr scan rules_loose.yar /usr/bin | wc -l"
./a.sh yr compile -o /dev/null rules.yar && echo compiled
./a.sh yr scan rules.yar samples
./a.sh sh -c "yr scan rules.yar /usr/bin | wc -l"
./a.sh yr scan -s rules.yar samples/coupon_new
./a.sh python3 ioc.py
docker compose down
cd ~ && rm -rf ~/ch23
```

`xref.py`의 마지막 두 숫자는 찾은 줄의 앞과 뒤로 보여 줄 줄 수입니다. `yr compile`은 규칙에 문법 오류가 있으면 오류 위치를 출력합니다. `/usr/bin`의 파일 수에는 심볼릭 링크도 들어 있고, `yr`도 링크를 함께 검사합니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `service "lab" is not running` | 이미지를 만드는 중이거나 실패함 | `docker compose ps -a`로 확인하고 `docker compose up -d --build`를 다시 실행 |
| `not found` (`xref.py`) | 찾을 문자열이 정확하지 않음 | `words.py`에 나온 문자열을 그대로 쓴다 |
| 규칙을 고쳤는데 결과가 그대로다 | 편집기가 새 파일로 바꿔 저장해 컨테이너에는 이전 내용이 보임 | `docker compose restart` 뒤 다시 검사 |
| 해시나 탐지된 파일 수가 다르다 | 이미지를 만든 날의 컴파일러와 패키지가 다름 | 주소와 해시는 달라도 된다. `rules.yar`가 정상 파일을 탐지하면 조건을 다시 확인 |
| ARM 기기에서 코드가 다르다 | `xref.py`가 x86-64 명령만 해석함 | x86-64 VM에서 실습한다 |

## 주의

- 연습용 프로그램은 무해하지만 실행하지 않고 분석하는 것이 이 실습의 규칙입니다.
- 실제 사고에서 나온 파일이나 인터넷에서 구한 표본을 이 폴더에서 열지 않습니다. 격리된 기기와 정해진 절차가 필요합니다.
