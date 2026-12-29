"""호스트(가상 머신을 실행하는 서버)의 설정을 읽어 기준과 비교한다(읽기만 한다)"""
import pathlib, sys
R = lambda p: pathlib.Path(p).read_text().strip() if pathlib.Path(p).exists() else '(없음)'
nested = next((p for p in ('/sys/module/kvm_intel/parameters/nested', '/sys/module/kvm_amd/parameters/nested') if pathlib.Path(p).exists()), '/없음')
T = [('ksm', '/sys/kernel/mm/ksm/run', ('0', '(없음)'), '메모리 페이지의 새 병합 중지'),
     ('ksm_pages', '/sys/kernel/mm/ksm/pages_shared', ('0', '(없음)'), '이미 병합된 페이지 없음'),
     ('nested', nested, ('0', 'N', '(없음)'), '중첩 가상화 끔'),
     ('smt', '/sys/devices/system/cpu/smt/control', ('off', 'forceoff'), '한 코어를 두 VM이 동시에 쓰지 않음'),
     ('kptr_restrict', '/proc/sys/kernel/kptr_restrict', ('1', '2'), '커널 주소 숨김'),
     ('bpf', '/proc/sys/kernel/unprivileged_bpf_disabled', ('1', '2'), '일반 사용자의 bpf 사용 차단')]
bad = 0
vm = 'hypervisor' in R('/proc/cpuinfo')
for name, p, good, why in T:
    v = R(p); ok = v in good; unknown = name == 'smt' and vm; bad += not ok and not unknown
    print(f'{"모름" if unknown else "OK  " if ok else "확인"} {name:<14}{v:<14}기준: {why}')
print(f'확인할 항목 {bad}개'); sys.exit(bool(bad))
