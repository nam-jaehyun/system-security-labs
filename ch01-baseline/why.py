"""열린 포트마다 필요한 이유가 allow.csv에 기록되어 있는지 확인한다. usage: python3 why.py now"""
import csv, sys
why = {r["port"]: f"{r['why']} ({r['who']})" for r in csv.DictReader(open("allow.csv", encoding="utf-8"))}; bad = 0
for proto, port, prog in sorted({tuple((l.split() + ["-"])[:3]) for l in open(sys.argv[1] + "/open-ports")}):
    note = why.get(port, "이유가 기록되지 않았다"); bad += port not in why; print(f"{proto:<4}{port:<6}{prog:<17}{note}")
print(f"이유가 없는 포트 {bad}개"); sys.exit(bad > 0)
