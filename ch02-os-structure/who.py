"""커널이 기록한 프로세스의 자격 증명을 본다. usage: python3 who.py [프로그램 이름 …]"""
import os, sys
names = sys.argv[1:] or ["systemd", "systemd-resolve", "cron", "bash"]
print(f"{'program':<17}{'pid':>7}{'uid(r/e/s)':>15}{'groups':>8}  {'CapEff':<18}{'seccomp':<8}")
seen = set()
for pid in sorted(filter(str.isdigit, os.listdir("/proc")), key=int):
    try: st = dict(l.rstrip("\n").split(":\t", 1) for l in open(f"/proc/{pid}/status") if ":\t" in l)
    except OSError: continue
    n = st["Name"]
    if n not in names or n in seen: continue
    seen.add(n); u = "/".join(st["Uid"].split()[:3])
    print(f"{n:<17}{pid:>7}{u:>15}{len(st['Groups'].split()):>8}  {st['CapEff']:<18}{ {'0': '-', '2': 'filter'}.get(st['Seccomp'], st['Seccomp']):<8}")
