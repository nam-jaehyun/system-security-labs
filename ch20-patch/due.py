"""예외 목록에서 다시 검토할 것을 찾는다. usage: python3 due.py 2026-12-27"""
import csv, datetime as dt, sys
today = dt.date.fromisoformat(sys.argv[1])
for r in csv.DictReader(open('exceptions.csv', encoding='utf-8')):
    left = (dt.date.fromisoformat(r['until']) - today).days; bad = []
    if left < 0: bad.append(f'{-left}일 지났다')
    elif left <= 14: bad.append(f'{left}일 남았다')
    bad += [msg for key, msg in (('why', '사유가 없다'), ('control', '보완 통제가 없다'), ('owner', '담당자가 없다')) if not r[key]]
    print(f'{"검토" if bad else "OK  "} {r["server"]:<7}{r["cve"]:<16}{r["until"]}  {", ".join(bad) or r["control"]}')
