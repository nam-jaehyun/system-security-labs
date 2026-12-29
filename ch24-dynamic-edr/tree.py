"""기록을 프로세스 트리로 그린다. usage: python3 tree.py 이름"""
import sys
from events import load
ev = load(sys.argv[1]); kids, name, does = {}, {}, {}
for e in ev:
    if e.pid not in name: name[e.pid] = e.prog; kids.setdefault(e.ppid, []).append(e.pid)
    if e.act == "exec": name[e.pid] = e.target.rsplit("/", 1)[-1]
    else: does.setdefault(e.pid, []).append(e)
def show(p, head="", rest=""):
    ks = kids.get(p, []); print(head + name[p])
    for e in does.get(p, []): print(rest + ("│  " if ks else "   ") + f"· {e.act} {e.target.replace('/home/manager', '~')}")
    for k in ks: show(k, rest + ("└─ " if k == ks[-1] else "├─ "), rest + ("   " if k == ks[-1] else "│  "))
for r in [p for pp, ks in kids.items() if pp not in name for p in ks]: show(r)
