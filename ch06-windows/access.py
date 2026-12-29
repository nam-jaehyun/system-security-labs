"""토큰과 SDDL로 접근을 판단한다. usage: python3 access.py 파일 read|write|… [토큰 …]"""
import sys; from sd import *
o = load()[sys.argv[1]]; T = tokens()
for t in sys.argv[3:] or T:
    ok, why = check(T[t], o, FILE[sys.argv[2]]); print(f"{t:<18}{sys.argv[2]:<12}{'yes' if ok else 'NO':<5}{why}")
