"""표본 이벤트에 규칙을 실행해 정탐, 오탐, 미탐을 센다. usage: python3 detect.py [표본…]"""
import json, sys
from rules import ALL
for f in sys.argv[1:] or ['sample/attack.jsonl', 'sample/normal.jsonl']:
    ev = [json.loads(l) for l in open(f, encoding='utf-8')]
    print(f'{f}: 이벤트 {len(ev)}개, 탐지해야 할 것 {sum(e.get("bad", 0) for e in ev)}개')
    bad = {e['t'] for e in ev if e.get('bad')}; seen = set()
    for r in ALL:
        for t, why in r(ev):
            seen.add(t); print(f'  {r.__name__:<14}{"정탐" if t in bad else "오탐"}  {t:>5}초  {why}')
    print(f'  정탐 {len(seen & bad)}, 오탐 {len(seen - bad)}, 미탐 {len(bad - seen)}')
