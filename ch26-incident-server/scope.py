"""침해 지표의 주소와 통신한 서버를 방화벽 로그에서 모두 찾는다. usage: python3 scope.py 주소…"""
import sys
from lib26 import outside
G = {}
for l in outside("firewall.csv")[1:]:
    t, a, b, p, n = l.split(",")
    if b in sys.argv[1:]: G.setdefault((a, b), []).append((t, int(n)))
for (a, b), v in sorted(G.items()): print(f"{a} -> {b}  {len(v):4} times  {v[0][0][5:16]} ~ {v[-1][0][5:16]}  max {max(n for _, n in v):,} bytes")
