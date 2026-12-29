"""자기 주소 공간의 주요 영역만 골라 출력한다. w+x는 모든 영역에서 센다. usage: python3 maps.py"""
import os
rows = []
for l in open("/proc/self/maps"):
    p = l.split(maxsplit=5); name = p[5].strip() if len(p) > 5 else "(anonymous)"
    s, e = (int(x, 16) for x in p[0].split("-")); key = (os.path.basename(name), p[1])
    if rows and rows[-1][0] == key and rows[-1][2] == s: rows[-1][2] = e
    else: rows.append([key, s, e])
want = ("python3", "[heap]", "libc.so.6", "[stack]")
print(f"{'start':<18}{'KiB':>7}  {'perm':<6}region")
for (n, perm), s, e in rows:
    if n.startswith(want): print(f"{s:<#18x}{(e - s) // 1024:>7}  {perm:<6}{n}")
print("w+x regions:", sum("w" in k[1] and "x" in k[1] for k, *_ in rows))
