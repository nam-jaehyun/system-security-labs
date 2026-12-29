"""SDDL을 읽고 접근을 판단하는 작은 도구. 윈도우 없이 규칙을 연습하려고 만든 것이라 자주 쓰는 부분만 다룬다."""
import json, re
SID = {"SY": "SYSTEM", "BA": "Administrators", "BU": "Users", "AU": "Authenticated Users", "WD": "Everyone", "CO": "CREATOR OWNER", "LS": "LOCAL SERVICE", "NS": "NETWORK SERVICE", "IU": "INTERACTIVE", "SU": "SERVICE", "AN": "ANONYMOUS"}
SID |= {"S-1-5-21-7-7-7-1001": "manager", "S-1-5-21-7-7-7-1002": "packer", "S-1-5-21-7-7-7-1101": "Finance"}      # 실습에서 정한 번호
LEVEL = {"LW": 1, "ME": 2, "HI": 3, "SI": 4}; LNAME = {1: "Low", 2: "Medium", 3: "High", 4: "System"}
FILE = {"read": 0x120089, "write": 0x120116, "execute": 0x1200A0, "modify": 0x1301BF, "full": 0x1F01FF, "delete": 0x10000, "change-acl": 0x40000}
SVC = {"query": 0x4, "start": 0x10, "stop": 0x20, "change-config": 0x2, "change-acl": 0x40000, "full": 0xF01FF}
RIGHT = {"FA": 0x1F01FF, "FR": 0x120089, "FW": 0x120116, "FX": 0x1200A0, "GA": 0x1F01FF, "GR": 0x120089, "GW": 0x120116, "GX": 0x1200A0,
         "RC": 0x20000, "SD": 0x10000, "WD": 0x40000, "WO": 0x80000, "CC": 1, "DC": 2, "LC": 4, "SW": 8, "RP": 0x10, "WP": 0x20, "DT": 0x40, "LO": 0x80, "CR": 0x100}

def rights(s):
    if s.startswith("0x"): return int(s, 16)
    m = 0
    for x in re.findall("..", s): m |= RIGHT[x]
    return m

def parse(s):
    """O:소유자 G:그룹 D:플래그(ACE)(ACE) S:(ML…)"""
    o = {"owner": None, "dacl": None, "flags": "", "level": 2, "sddl": s}
    for k, body in re.findall(r"([OGDS]):((?:[^:(]|\([^)]*\))*?)(?=[OGDS]:|$)", s):
        if k == "O": o["owner"] = body
        if k == "D":
            o["flags"] = body.split("(")[0]; o["dacl"] = None if "NO_ACCESS_CONTROL" in body else []
            for t, f, r, _, _, sid in (a.split(";") for a in re.findall(r"\(([^)]*)\)", body)):
                o["dacl"].append(dict(type="allow" if t == "A" else "deny", inherited="ID" in f, only="IO" in f, mask=rights(r), sid=sid))
        if k == "S":
            for a in re.findall(r"\(ML;[^;]*;[^;]*;;;(\w\w)\)", body): o["level"] = LEVEL[a]
    return o

def names(mask, table=FILE):
    for n in ("full", "modify"):
        if n in table and mask == table[n]: return n
    out = [n for n, m in table.items() if n not in ("full", "modify") and mask & m == m]
    return "+".join(out) or hex(mask)

def check(token, o, want):
    """AccessCheck를 줄여 옮긴 것. (허용 여부, 이유)를 돌려준다"""
    if token["level"] < o["level"] and want & 0xD0156: return False, f"integrity: {LNAME[token['level']]} cannot write to {LNAME[o['level']]}"
    if o["dacl"] is None: return True, "no DACL: everyone gets everything"
    left = want
    if o["owner"] in token["sids"]: left &= ~0x60000                 # 소유자는 DACL을 읽고 바꿀 수 있다
    for i, a in enumerate(o["dacl"], 1):
        hit = a["sid"] in token["sids"] or (a["type"] == "deny" and a["sid"] in token["deny_only"])
        if a["only"] or not hit: continue
        if a["type"] == "deny" and a["mask"] & left: return False, f"ACE {i}: deny {SID.get(a['sid'], a['sid'])}"
        if a["type"] == "allow": left &= ~a["mask"]
        if not left: return True, f"ACE {i}: allow {SID.get(a['sid'], a['sid'])}"
    return not left, "owner" if not left else "no ACE allows it"

def load(p="objects.json"): return {k: parse(v) for k, v in json.load(open(p)).items()}
def tokens(p="tokens.json"):
    t = json.load(open(p))
    for v in t.values(): v["level"] = LEVEL[v["integrity"]]; v.setdefault("deny_only", [])
    return t
