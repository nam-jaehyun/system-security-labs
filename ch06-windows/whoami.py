"""토큰 다섯 개를 나란히 본다"""
from sd import *
for n, t in tokens().items(): print(f"{n:<18}{LNAME[t['level']]:<8}{', '.join(SID[s] for s in t['sids'] if s not in ('WD', 'AU', 'IU'))}" + (f"   deny-only: {', '.join(SID[s] for s in t['deny_only'])}" if t["deny_only"] else ""))
