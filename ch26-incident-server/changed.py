"""배포한 날의 기준선과 비교해 해시가 다른 파일만 보여 준다. usage: python3 changed.py"""
from lib26 import baseline, files
B, N = baseline(), {p: v for p, v in files().items() if not p.startswith("/var/log")}
for p, (h, t, u) in sorted(N.items(), key=lambda x: x[1][1]):
    if B.get(p) != h: print(f"{'new    ' if p not in B else 'changed'}  {t:%m-%d %H:%M:%S}  {u:<7} {p}")
gone = [p for p in B if p not in N and p.startswith(("/srv", "/etc", "/home", "/var"))]; print(f"same {sum(B.get(p) == v[0] for p, v in N.items())}, missing {len(gone)}")
