"""커널 로그에서 market-report 프로필의 줄을 골라 읽는다. 프로필을 마지막으로 적재한 뒤의 로그만 본다. usage: sudo python3 denied.py"""
import re, subprocess
out = subprocess.run(["journalctl", "-k", "--no-pager", "--since", "-10min"], capture_output=True, text=True).stdout
seen = {}
for l in out.splitlines():
    if 'name="market-report"' in l and "STATUS" in l: seen = {}; continue        # 프로필을 새로 적재했다
    if 'profile="market-report"' not in l: continue
    g = dict(re.findall(r'(\w+)="([^"]*)"', l)); what = g.get("name") or f"network {g.get('family', '')} {g.get('sock_type', '')}"
    k = (g["apparmor"], g["operation"], g.get("requested_mask", ""), what); seen[k] = seen.get(k, 0) + 1
print(f"{'result':<9}{'operation':<11}{'mask':<8}target")
for r, o, m, w in seen: print(f"{r:<9}{o:<11}{m:<8}{w}")
print("kinds:", len(seen))
