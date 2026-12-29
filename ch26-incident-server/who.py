"""한 주소의 웹 요청을 시간순으로 보여 준다. 같은 요청이 반복되면 한 줄로 줄인다. usage: python3 who.py 주소"""
import sys
from lib26 import outside, web
last = None; rows = []
for l in outside("web.log"):
    t, ip, m, u, c = web(l)
    if ip != sys.argv[1]: continue
    if last == (m, u, c): rows[-1][1] += 1; rows[-1][2] = t
    else: rows.append([t, 1, t, m, u, c]); last = (m, u, c)
for t, n, e, m, u, c in rows: print(f"{t:%m-%d %H:%M:%S}  {m:<4} {u:<24} {c}" + (f"   x{n}, until {e:%H:%M:%S}" if n > 1 else ""))
