"""Sigma를 본뜬 규칙을 기록에 적용한다. usage: python3 detect.py 규칙.yml 이름…"""
import sys, yaml
from events import load
OP = {"": lambda a, b: a == b, "endswith": str.endswith, "startswith": str.startswith, "contains": str.__contains__}
def match(cond, e): return all(OP[(k + "|").split("|")[1]](str(getattr(e, k.split("|")[0])), v) for k, v in cond.items())

class Detector:
    """이벤트를 하나씩 받아 일치한 규칙을 돌려준다. sequence는 같은 프로세스 트리에서 순서대로 일어났는지 확인한다"""
    def __init__(self, path): self.R = yaml.safe_load(open(path)); self.root, self.step, self.done = {}, {}, set()
    def feed(self, e):
        self.root.setdefault(e.pid, self.root.get(e.ppid, e.pid)); root = self.root[e.pid]; hit = set()
        for r in self.R:
            if "when" in r and match(r["when"], e) and not ("not" in r and match(r["not"], e)):
                yield r["level"], r["title"], e
                hit.add(r.get("id"))
        for r in self.R:
            key = (root, r["title"])
            if "sequence" not in r or key in self.done: continue
            step = self.step.setdefault(key, {})          # 몇 번째까지 이어졌나 → 첫 이벤트의 시각
            for i in reversed(range(len(r["sequence"]))):
                t = e.ms if i == 0 else step.get(i - 1)
                if r["sequence"][i] in hit and t is not None and e.ms - t <= r["within_ms"]: step[i] = t
            if len(r["sequence"]) - 1 in step: self.done.add(key); yield r["level"], r["title"], e

if __name__ == "__main__":
    for n in sys.argv[2:]:
        d = Detector(sys.argv[1]); hits = [h for e in load(n) for h in d.feed(e)]
        print(f"{n:<13} {len(hits)} alerts"); [print(f"  {l:<9} {t:<46} {e.prog}") for l, t, e in hits]
