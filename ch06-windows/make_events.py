"""연습용 이벤트 기록을 만든다. 실제 컴퓨터의 기록이 아니다. usage: python3 make_events.py > events.jsonl"""
import json
def e(t, id, **k): print(json.dumps(dict(time=f"2026-12-26T{t}", id=id, **k), ensure_ascii=False))
e("08:58:11", 4624, user="packer", type=2, ip="-"); e("09:02:40", 4624, user="manager", type=2, ip="-")
e("09:03:05", 4688, user="manager", process="EXCEL.EXE", parent="explorer.exe")
e("11:20:17", 4625, user="packer", type=2, ip="-"); e("11:20:31", 4624, user="packer", type=2, ip="-")
for i, u in enumerate(["admin", "manager", "manager", "manager", "manager", "manager", "manager"]): e(f"22:4{i}:0{i}", 4625, user=u, type=10, ip="10.0.0.77")
e("22:47:30", 4624, user="manager", type=10, ip="10.0.0.77"); e("22:47:30", 4672, user="manager")
e("22:49:12", 4688, user="manager", process="powershell.exe", parent="explorer.exe")
e("22:51:44", 4720, user="manager", target="helpdesk2"); e("22:51:58", 4732, user="manager", target="helpdesk2", group="Administrators")
e("22:55:20", 7045, user="manager", service="PrinterUpdate", path=r"C:\Users\Public\u.exe"); e("23:01:09", 1102, user="manager")
