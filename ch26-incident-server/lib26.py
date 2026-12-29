"""수집한 사본(case)을 읽는 함수. 모두 읽기만 한다"""
import hashlib, re, tarfile
from datetime import datetime, timedelta, timezone
KST = timezone(timedelta(hours=9)); TAR = "case/3-files.tar"
def files():
    """사본에 있는 파일: 경로 → (해시, 수정 시각, 소유자)"""
    with tarfile.open(TAR) as t: return {"/" + m.name: (hashlib.sha256(t.extractfile(m).read()).hexdigest(), datetime.fromtimestamp(m.mtime, KST), m.uname) for m in t if m.isfile()}
def text(path):
    with tarfile.open(TAR) as t: return t.extractfile(path.lstrip("/")).read().decode().splitlines()
outside = lambda n: open("case/outside/" + n).read().splitlines()
baseline = lambda: {p: h for h, p in (l.split("  ", 1) for l in outside("baseline.txt"))}
def web(l): m = re.match(r'(\S+) - - \[(.+?)\] "(\S+) (\S+) [^"]+" (\d+)', l); return datetime.strptime(m[2], "%d/%b/%Y:%H:%M:%S %z"), m[1], m[3], m[4], m[5]
def auth(l): t, _, rest = l.split(" ", 2); return datetime.fromisoformat(t), rest
