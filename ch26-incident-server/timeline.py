"""로그 서버의 로그와 서버의 파일 시각을 시간순으로 합친다. 같은 줄이 반복되면 한 줄로 줄인다. usage: python3 timeline.py ioc.txt"""
import re, sys
from datetime import datetime
from lib26 import KST, auth, baseline, files, outside, web
I = [l.split()[0] for l in open(sys.argv[1]) if l.strip()]; E = []; B = baseline()
for l in outside("web.log"):
    t, ip, m, u, c = web(l)
    if ip in I: E.append((t, "web", ip, f"{m} {u if c != '404' else '(missing pages)'} {c}"))
for l in outside("auth.log"):
    t, x = auth(l)
    if any(i in x for i in I): E.append((t, "auth", re.search(r"(?:for|user) (\S+)", x)[1], x.split(": ", 1)[1].split(" port")[0]))
    elif "COMMAND" in x: E.append((t, "sudo", "deploy", x.split("COMMAND=")[1].replace("/usr/bin/", "")))
for p, (h, t, u) in files().items():
    if B.get(p) != h and "/log/" not in p: E.append((t, "file", u, p))
for l in outside("firewall.csv")[1:]:
    t, a, b, p, n = l.split(",")
    if b in I and a == "172.16.10.11": E.append((datetime.strptime(t, "%Y-%m-%d %H:%M:%S").replace(tzinfo=KST), "net", b, "small signal out" if int(n) < 1000 else f"{int(n):,} bytes out"))
G = {}
for t, *k in sorted(E): G.setdefault(tuple(k), []).append(t)
for k, t in sorted(G.items(), key=lambda x: x[1][0]): print(f"{t[0]:%d %H:%M:%S}  {k[0]:<4}  {k[1]:<13} {k[2][:66]}" + (f"  x{len(t)}" if len(t) > 1 else ""))
