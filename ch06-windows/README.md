# 6강 윈도우 보안 구조

윈도우 컴퓨터 없이, 윈도우가 접근을 판단하는 규칙을 작은 프로그램으로 따라 해 봅니다. 권한을 문자열로 적은 SDDL을 읽고, 토큰과 비교해 접근을 판단하고, 과도한 권한을 찾아 고친 뒤, 연습용으로 만든 이벤트 기록에서 침해 흔적을 찾습니다.

## 필요한 것

- 1강에서 준비한 실습 VM (Ubuntu 24.04). 따로 설치할 것은 없습니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `sd.py` | SDDL 읽기와 접근 판단. 자주 쓰는 부분만 다룬다 |
| `tokens.json`, `whoami.py` | 토큰 다섯 개와 이를 보여 주는 프로그램 |
| `objects.json`, `read.py`, `access.py` | 파일 일곱 개의 SDDL, 읽기 쉬운 형태로 풀기, 접근 판단 |
| `services.json`, `audit.py`, `fix.py` | 프로그램과 서비스의 SDDL, 과도한 권한 찾기와 고치기 |
| `events.jsonl`, `make_events.py`, `events.py` | 연습용 이벤트 기록과 읽는 프로그램 |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch06-windows ~/ch06 && cd ~/ch06
python3 whoami.py                                   # 토큰 다섯 개
python3 read.py sales.xlsx                          # SDDL 풀어 읽기
python3 access.py sales.xlsx write                  # 접근 판단
python3 access.py bonus.xlsx read packer manager    # 명시적 거부
python3 access.py order.xlsx read packer            # 상속된 거부
python3 access.py empty.txt read manager-elevated   # 빈 DACL
python3 access.py empty.txt change-acl packer manager-elevated
python3 access.py hosts write manager manager-elevated   # 권한 상승 전후
python3 access.py hosts read manager-browser            # 읽기는 허용
python3 access.py download.tmp write manager-browser      # Low 무결성 파일
python3 audit.py                                    # 과도한 권한 찾기
python3 fix.py; python3 audit.py
python3 events.py count                             # 이벤트 세기, 읽기, 규칙
python3 events.py list
python3 events.py rules
cd ~ && rm -rf ~/ch06
```

`fix.py`는 `LabelPrinter` 서비스에서 로그인한 사용자의 설정 변경(DC), 시작(RP), 중지(WP) 권한을 뺍니다. 고친 뒤에는 `OrderSync` 서비스와 같은 권한이 됩니다. 서비스의 상태 조회는 그대로 할 수 있습니다.

`services.json`을 처음으로 되돌리려면 `cp ~/system-security-labs/ch06-windows/services.json .`을 실행합니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `KeyError: 'sales'` | 확장자를 빠뜨림 | `sales.xlsx`처럼 `objects.json`에 적힌 이름을 그대로 쓴다 |
| `audit.py`가 처음부터 0을 보인다 | `fix.py`를 이미 실행함 | 위의 명령으로 `services.json`을 되돌린다 |
| `ModuleNotFoundError: No module named 'sd'` | `sd.py`가 없음 | 폴더 전체를 다시 복사한다 |

## 주의

`events.jsonl`의 이름, 주소, 시각은 모두 가상의 값입니다. `sd.py`는 규칙을 배우려고 줄여 쓴 것이므로, 실제 윈도우의 권한은 그 컴퓨터에서 `icacls`나 `Get-Acl`로 확인합니다.
