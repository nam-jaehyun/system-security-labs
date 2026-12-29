# system-security-labs

「시스템 보안」 강의의 "따라 해 보기" 실습 파일 저장소입니다. 슬라이드에는 명령과 확인할 출력만 싣고, 전체 파일과 실행 순서는 이 저장소에 둡니다. 폴더 번호는 강의 번호와 같습니다.

가상의 온라인 식품 쇼핑몰 하늘마켓(market.example.com)의 서버 역할을 실습 VM 한 대가 맡습니다. 설정을 바꾸는 실습이 많으므로 **내가 만든 실습 VM에서만** 실행합니다(아래 "주의").

실습 VM의 홈 디렉터리에서 받아 `~/system-security-labs`에 둡니다.

```bash
cd ~
git clone https://github.com/nam-jaehyun/system-security-labs
```

## 강의별 폴더

| 폴더 | 강의 | 내용 | 환경 |
|---|---|---|---|
| [ch01-baseline](ch01-baseline/) | 1강 위협 모델과 실습 환경 | 공격 표면 목록 만들기, 열린 포트와 setuid 파일 확인, 기준선과 비교하기, 이유가 없는 포트 찾기 | sec-1 |
| [ch02-os-structure](ch02-os-structure/) | 2강 운영체제의 보안 구조 | strace로 시스템 콜 추적하기, EACCES와 EPERM 비교, 프로세스의 UID와 Capabilities, 주소 공간, 커널 로그에서 거부한 보안 모듈 찾기 | sec-1 |
| [ch03-accounts-pam](ch03-accounts-pam/) | 3강 리눅스 계정과 PAM | 계정과 비밀번호 해시, PAM 스택과 계정 잠금, 지나치게 넓은 sudo 규칙 고치기, 퇴사자 계정 비활성화 | sec-1 (Docker) |
| [ch04-permissions](ch04-permissions/) | 4강 파일 권한, ACL, Capabilities | 사용자별 권한 계산, umask와 특수 권한, ACL과 mask, Capability 하나로 80번 포트 열기, 지나치게 넓은 권한 찾고 고치기 | sec-1 (Docker) |
| [ch05-mac](ch05-mac/) | 5강 SELinux와 AppArmor | AppArmor 프로필 적용하고 다듬기, 거부 로그 읽기, SELinux의 레이블과 허용 규칙 조회하기 | sec-1 (Docker) |
| [ch06-windows](ch06-windows/) | 6강 윈도우 보안 구조 | 토큰과 SDDL로 접근 판단하기, 지나치게 넓은 권한 찾고 고치기, 이벤트 로그 상관 분석 (윈도우 없이 Python으로) | sec-1 |
| [ch07-active-directory](ch07-active-directory/) | 7강 Active Directory | Samba로 도메인 만들기, Kerberos 티켓 확인, 그룹 정책(GPO), 설정 실수 아홉 가지 점검하고 고치기, 로그인 실패 로그 | sec-1 (Docker) |
| [ch08-boot-tpm-luks](ch08-boot-tpm-luks/) | 8강 Secure Boot, TPM, 디스크 암호화 | 서명과 폐기 목록 확인, 소프트웨어 TPM으로 측정과 봉인, LUKS 볼륨과 복구 키, 헤더 백업과 복구 | sec-1 (Docker) |
| [ch09-memory-asm](ch09-memory-asm/) | 9강 메모리 구조와 어셈블리 읽기 | 변수와 함수의 메모리 영역, 함수의 어셈블리 읽기, 디버거로 스택 프레임과 비정상 종료한 위치 찾기, 최적화한 코드와 비교 | sec-1 (Docker) |
| [ch10-stack](ch10-stack/) | 10강 스택 오버플로와 방어 | 옆 변수를 덮어쓰는 버퍼 오버플로, 카나리와 FORTIFY와 AddressSanitizer 비교, 컴파일러 경고, 코드 수정과 경계값 테스트 | sec-1 (Docker) |
| [ch11-heap](ch11-heap/) | 11강 힙 오류와 Use After Free | 힙 청크의 크기와 재사용 보기, Use After Free와 이중 해제, 힙 오버플로, 누수를 AddressSanitizer와 Valgrind로 찾기, 소유권을 정해 고치기 | sec-1 (Docker) |
| [ch12-mitigations](ch12-mitigations/) | 12강 ASLR, NX, CFI | ASLR과 PIE, 페이지 권한과 MDWE, RELRO, CFI를 켜고 끈 실행 파일 비교, 보호 기능 점검 프로그램 | sec-1 (Docker) |
| [ch13-int-fmt-race](ch13-int-fmt-race/) | 13강 정수, 포맷 스트링, 레이스 컨디션 | 정수 오버플로와 부호 변환을 경고와 Sanitizer로 찾기, 포맷 스트링 취약점, TOCTOU와 경로 탐색을 O_NOFOLLOW와 openat2로 막기, 데이터 레이스 | sec-1 (Docker) |
| [ch14-safe-c-rust](ch14-safe-c-rust/) | 14강 안전한 C와 Rust | 배열 범위를 벗어난 읽기, 해제 후 사용, 데이터 레이스를 C와 Rust로 비교하기, unsafe 금지, 함수 하나를 Rust로 바꿔 같은 테스트 실행하기 | sec-1 (Docker) |
| [ch15-fuzzing](ch15-fuzzing/) | 15강 퍼징 | 직접 쓴 쿠폰 파일 파서를 libFuzzer로 퍼징하기, 크래시 입력 최소화와 분류, 수정한 뒤 회귀 테스트와 커버리지 측정 | sec-1 (Docker) |
| [ch16-sandbox](ch16-sandbox/) | 16강 seccomp와 샌드박스 | 작은 서비스를 systemd 설정으로 단계마다 제한하고 점수와 할 수 있는 일 비교하기, seccomp와 Landlock, 권한 분리 예제 | sec-1 (Docker) |
| [ch17-containers](ch17-containers/) | 17강 컨테이너 격리 | 네임스페이스 직접 만들기, 이미지 레이어에 남은 파일 찾기, 위험한 설정 점검과 고치기, rootless 컨테이너, 실행 중 달라진 것 찾기 | sec-1 (Docker, Podman) |
| [ch18-virtualization](ch18-virtualization/) | 18강 가상화와 클라우드 호스트 | 가상 장치 세고 줄이기, QEMU 프로세스의 권한 제한, CPU 취약점 상태 확인, 원격 증명(Remote Attestation)의 흐름, 호스트 설정 점검 | sec-1 (Docker) |
| [ch19-hardening-automation](ch19-hardening-automation/) | 19강 서버 보안 설정 자동화 | 보안 설정 기준 점검, Ansible로 두 서버에 적용, 드리프트 탐지, 예외 관리, Golden Image 빌드 | sec-1 (Docker) |
| [ch20-patch](ch20-patch/) | 20강 취약점과 패치 관리 | 패키지 목록과 취약점 데이터 비교, CVSS 4.0 점수 계산, KEV와 EPSS로 우선순위 정하기, 갱신 뒤 재시작할 프로세스 찾기, 예외 목록 검토 | sec-1 (Docker) |
| [ch21-logs-ebpf](ch21-logs-ebpf/) | 21강 로그, 감사, eBPF | 로그에서 믿을 수 있는 필드, auditd와 bpftrace로 같은 동작 비교하기, 로그 전송과 해시 체인 검증, 탐지 규칙 시험 | sec-1 (auditd, bpftrace, Docker) |
| [ch22-malware](ch22-malware/) | 22강 악성코드의 구조 | 가상의 행위 로그를 ATT&CK 전술로 분류하기, 비콘의 접속 간격과 파일 변경 속도, 추가 전용 백업과 복구 | sec-1 (Docker) |
| [ch23-static-analysis](ch23-static-analysis/) | 23강 정적 분석 | 무해한 연습용 프로그램을 실행하지 않고 분석하기, 문자열과 Import, 상호 참조로 실행 조건 찾기, YARA 규칙의 오탐과 미탐, 침해 지표 정리 | sec-1 (Docker) |
| [ch24-dynamic-edr](ch24-dynamic-edr/) | 24강 동적 분석과 EDR | 네트워크를 끊은 컨테이너에서 무해한 프로그램 관찰하기, 프로세스 트리, 상관 분석 규칙, 탐지 즉시 일시 정지하는 작은 EDR | sec-1 (Docker, 관리자 권한) |
| [ch25-forensics](ch25-forensics/) | 25강 디스크와 메모리 포렌식 | 가상 사건의 디스크 이미지 두 개에서 삭제된 파일과 시각 분석, 시간대 맞추기, 통합 타임라인, 프로세스 메모리 덤프에서 문자열 찾기 | sec-1 (Docker, 관리자 권한) |
| [ch26-incident-server](ch26-incident-server/) | 26강 종합: 침해 서버 조사 | 가상 사고의 흔적이 남은 서버에서 증거 수집, 지워진 로그 찾기, 기준선과 비교, 침입 경로와 타임라인, 새 서버로 복구 | sec-1 (Docker) |

## 실습 환경

- Ubuntu 24.04 LTS(x86-64), 4 vCPU, 메모리 8GB, 디스크 60GB인 VM 한 대
- Docker와 Compose (1강 11단계에서 설치)
- 실습 전에 VM의 스냅숏을 만들어 두면 언제든 처음으로 돌아갈 수 있습니다. 1강에서 Docker를 설치한 뒤에 하나 더 만들어 두면 뒤의 실습을 그 상태에서 시작할 수 있습니다.

## 주의

- 평소에 쓰는 컴퓨터나 회사, 학교의 서버에서 실행하지 않습니다. 관리자 권한으로 설정을 바꾸는 명령이 들어 있습니다.
- 허가 없이 다른 사람의 시스템에 접속하거나 점검하면 정보통신망법 등에 어긋납니다.

## 라이선스

[MIT License](LICENSE)
