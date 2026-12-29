"""과도한 권한을 찾는다: 범위가 넓은 그룹(Everyone, Authenticated Users, Users, INTERACTIVE)에 파일 쓰기나 서비스 변경·시작·중지를 허용한 것"""
from sd import *
SVC_BAD = ((0xC0002, "reconfigure"), (0x10, "start"), (0x20, "stop"))      # DC·WD·WO, RP, WP
WIDE = {"WD", "AU", "BU", "IU"}; n = 0
for k, o in load("services.json").items():
    svc = k.startswith("service:"); bad = []
    if o["dacl"] is None: bad.append("no DACL: everyone has full control")
    for a in o["dacl"] or []:
        if a["type"] != "allow" or a["sid"] not in WIDE: continue
        can = [t for m, t in SVC_BAD if svc and a["mask"] & m]
        if can: bad.append(f"{SID[a['sid']]} can {', '.join(can)}")
        if not svc and a["mask"] & 0xD0156: bad.append(f"{SID[a['sid']]} can write ({names(a['mask'])})")
        if not svc and "key" in k and a["mask"] & 1: bad.append(f"{SID[a['sid']]} can read a secret")
    n += len(bad); print(f"{'CHECK' if bad else 'ok':<6}{k:<27}{'; '.join(bad)}")
print("to fix:", n)
