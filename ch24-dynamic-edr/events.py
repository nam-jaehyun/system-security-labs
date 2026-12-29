"""센서의 기록 한 줄을 읽는다: 시각(ms)|행동|PID|부모 PID|프로그램|대상"""
from collections import namedtuple
E = namedtuple("E", "ms act pid ppid prog target")
def parse(line): a = line.rstrip("\n").split("|", 5); return E(int(a[0]), a[1], int(a[2]), int(a[3]), a[4], a[5]) if len(a) == 6 and a[0].isdigit() else None
load = lambda name: [e for e in map(parse, open(f"logs/{name}.log")) if e]
