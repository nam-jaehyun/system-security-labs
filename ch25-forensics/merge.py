"""두 이미지의 파일 시각(out/*.body)과 PC의 장치 로그(out/syslog, UTC)를 한국 시각으로 맞춰 타임라인 하나로 합친다. usage: merge.py 시작시각"""
import sys
from datetime import datetime, timedelta, timezone
KST = timezone(timedelta(hours=9)); E = []
for src in ("pc", "usb"):
    for l in open(f"/lab/out/{src}.body"):
        f = l.rstrip("\n").split("|"); name, size = f[1].replace(f"/{src}/", "").replace(" (deleted)", ""), f[6]; gone = "deleted" in f[1]
        if "$" in name and "Orphan" not in name or "Volume" in name or f[3].startswith("d/"): continue
        T = {}
        for what, t in zip(("read", "written", "changed", "created"), map(int, f[7:11])): T.setdefault(t, []).append(what)
        for t, w in T.items(): E.append((datetime.fromtimestamp(t, KST), src, name.split("/")[-1] + (" *" if gone else ""), ", ".join(w)))
for l in open("/lab/out/syslog"):
    a = l.rstrip().split("kernel: "); E.append((datetime.strptime("2026 " + l[:15], "%Y %b %d %H:%M:%S").replace(tzinfo=timezone.utc).astimezone(KST), "log", a[1], ""))
for t, s, n, w in sorted(E):
    if t.strftime("%m-%d %H:%M") >= "12-18 " + sys.argv[1] and t.strftime("%m-%d") == "12-18": print(f"{t:%H:%M:%S}  {s:<4} {n:<52} {w}".rstrip())
