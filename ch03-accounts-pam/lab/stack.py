"""PAM 스택을 위에서 아래로 따라가며 판정을 보여 주는 모의 프로그램. usage: stack.py 통과한_모듈,…  (스택은 아래 S)"""
import sys
S = [("required", "faillock preauth"), ("requisite", "nologin"), ("sufficient", "sss"), ("required", "unix"), ("required", "otp")]
ok = set(sys.argv[1].split(","))
fail = None; end = "end of stack"
for ctl, m in S:
    key = m.split()[0]; good = key in ok
    print(f"{ctl:<11}{m:<18}{'pass' if good else 'fail'}")
    if good:
        if ctl == "sufficient" and not fail: end = f"sufficient {key} passed"; break
    elif ctl != "sufficient":
        fail = fail or key
        if ctl == "requisite": end = f"requisite {key} failed"; break
print(f"=> {'DENY (' + fail + ')' if fail else 'ALLOW'}, stopped at: {end}")
