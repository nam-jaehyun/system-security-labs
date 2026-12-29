"""SDDL 한 줄을 읽기 쉬운 형태로 바꾼다. usage: python3 read.py sales.xlsx"""
import sys; from sd import *
o = load()[sys.argv[1]]; print(o["sddl"]); print("owner    :", SID.get(o["owner"], o["owner"]), "  inherits:", "no (P)" if "P" in o["flags"] else "yes")
for i, a in enumerate(o["dacl"], 1): print(f"ACE {i}    : {a['type']:<6}{SID.get(a['sid'], a['sid']):<21}{names(a['mask']):<24}{'inherited' if a['inherited'] else ''}")
print("integrity:", LNAME[o["level"]])
