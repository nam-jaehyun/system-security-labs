"""이벤트를 시간순으로 읽고, 규칙으로 침해 흔적을 찾는다. usage: python3 events.py list|count|rules"""
import json, sys
from collections import Counter
from datetime import datetime
E = sorted((json.loads(l) for l in open("events.jsonl")), key=lambda e: e["time"]); T = lambda e: datetime.fromisoformat(e["time"])
NAME = {4624: "logon", 4625: "logon failed", 4672: "admin rights", 4688: "process", 4720: "user created", 4732: "added to group", 7045: "service installed", 1102: "log cleared"}
if sys.argv[1] == "count":
    for (i, n) in sorted(Counter(e["id"] for e in E).items()): print(f"{i}  {NAME[i]:<18}{n}")
if sys.argv[1] == "list":
    for e in E:
        if e["time"] >= "2026-12-26T22:46": print(e["time"][11:], e["id"], f"{NAME[e['id']]:<18}" + " ".join(f"{k}={v}" for k, v in e.items() if k not in ("time", "id")))
if sys.argv[1] == "rules":
    for ok in (e for e in E if e["id"] == 4624 and e["ip"] != "-"):
        bad = [e for e in E if e["id"] == 4625 and e["ip"] == ok["ip"] and 0 <= (T(ok) - T(e)).total_seconds() < 600]
        if len(bad) >= 5: print(f"guessing then logon   {ok['time'][11:]}  {len(bad)} failures, then {ok['user']} from {ok['ip']} (type {ok['type']})")
    new = {e["target"]: e for e in E if e["id"] == 4720}
    for e in E:
        if e["id"] == 4732 and e["group"] == "Administrators" and e["target"] in new: print(f"new admin account     {e['time'][11:]}  {e['target']}, {int((T(e) - T(new[e['target']])).total_seconds())}s after it was created")
        if e["id"] == 7045 and "\\Users\\" in e["path"]: print(f"service in user dir   {e['time'][11:]}  {e['service']}  {e['path']}")
        if e["id"] == 1102: print(f"log cleared           {e['time'][11:]}  by {e['user']}")
