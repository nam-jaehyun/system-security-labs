"""인사 명단과 서버의 계정을 비교한다: 명단에 없는 계정과 종료일이 지난 계정을 찾는다"""
import csv, datetime, pwd, spwd
hr = {r["account"]: r for r in csv.DictReader(open("/lab/hr.csv"))}; today = datetime.date.today(); n = 0
for p in pwd.getpwall():
    if p.pw_uid < 1000 or p.pw_name == "nobody": continue
    r, s = hr.get(p.pw_name), spwd.getspnam(p.pw_name)
    off = 0 <= s.sp_expire <= (today - datetime.date(1970, 1, 1)).days
    why = "not in the list" if not r else f"left on {r['until']}" if r["until"] and r["until"] < str(today) else ""
    n += bool(why and not off); print(f"{p.pw_name:<10}{(r or {}).get('owner', '-'):<11}{'disabled' if off else 'usable':<10}{why}")
print("usable accounts to close:", n)
