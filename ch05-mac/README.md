# 5강 SELinux와 AppArmor

매출을 더하는 작은 프로그램에 AppArmor 프로필을 적용하고, complain 모드에서 enforce 모드까지 정책을 다듬습니다. SELinux는 켜지 않고, 컨테이너 안에서 Fedora의 정책 파일을 읽어 레이블과 규칙을 조회합니다.

## 필요한 것

- 1강에서 준비한 실습 VM (Ubuntu 24.04, AppArmor가 켜져 있음, Docker 포함). SELinux 이미지를 만들 때 패키지를 받으므로 인터넷이 필요합니다.

## 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `market-report` | 주문 목록을 읽어 합계를 보고서로 저장하는 프로그램. `check`를 붙이면 필요 없는 접근 네 가지를 시도한다(열거나 실행해 보기만 한다) |
| `profile-0`, `profile-1`, `profile-2` | complain 모드 프로필, 규칙이 하나 빠진 프로필, 완성한 프로필 |
| `setup.sh` | 설치(`up`), 정리(`down`), 상태(`state`) |
| `denied.py` | 커널 로그에서 이 프로필의 줄을 골라 읽는다 |
| `se.sh`, `selinux/` | SELinux 정책을 읽는 컨테이너와 연습용으로 만든 거부 로그(`avc.txt`) |

## 실행 순서

```bash
cd ~/system-security-labs && git pull && cd ~
cp -r system-security-labs/ch05-mac ~/ch05 && cd ~/ch05
sudo aa-status | head -3
sudo ./setup.sh up
sudo market-report check                                             # 프로필 없이 실행
sudo apparmor_parser -r profile-0 && sudo market-report check       # complain 모드
sudo python3 denied.py
sudo apparmor_parser -r profile-1 && sudo market-report             # enforce 모드: 쓰기 규칙이 빠졌다
sudo python3 denied.py
sudo chmod -R 777 /srv/market; sudo market-report                   # 777로도 해결되지 않는다
diff profile-1 profile-2
sudo apparmor_parser -r profile-2 && sudo market-report check       # 완성한 프로필
sudo python3 denied.py
./se.sh labels                                                       # 경로별 기본 레이블
./se.sh rules                                                        # 허용 규칙 조회
./se.sh why                                                          # 거부 로그 분석
sudo ./setup.sh down; sudo ./setup.sh state                         # 되돌리고 확인
sudo aa-status | head -2 | tail -1
docker rmi ch05-selinux
cd ~ && rm -rf ~/ch05
```

프로필과 정책 규칙의 수는 설치한 패키지와 버전에 따라 다릅니다. 실습 전후의 프로필 수가 같은지 확인합니다.

## 자주 만나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| 로그가 몇 줄 빠졌다 | 짧은 시간에 로그가 몰려 커널이 일부를 생략함(Rate Limit, 기본 간격 5초) | 5초 넘게 쉬고 다시 실행한다 |
| `profile=unconfined`로 나온다 | 프로필이 적재되지 않음 | `sudo apparmor_parser -r 파일`을 다시 실행 |
| `se.sh`가 오래 걸린다 | 처음에 이미지를 만드는 중 | 패키지를 받는 동안 기다린다. 네트워크에 따라 몇 분 걸릴 수 있다 |

## 주의

실습을 마치면 반드시 `sudo ./setup.sh down`으로 지우고 `state`로 확인합니다. 이미 있던 프로필은 바꾸지 않습니다.
