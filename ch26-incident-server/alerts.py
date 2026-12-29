"""이번 사고에서 얻은 탐지 규칙 네 개를 로그 서버의 사흘 치 로그에 적용해, 첫 경고가 언제 울렸을지 확인한다. usage: python3 alerts.py"""
from datetime import timedelta
from lib26 import auth, outside, web
W = [web(l) for l in outside("web.log")]; A = [auth(l) for l in outside("auth.log")]; hits = {}
def hit(rule, t): hits.setdefault(rule, []).append(t)
fail = {}
for t, ip, m, u, c in W:
    if u.endswith("/login") and c == "401":
        q = fail.setdefault(ip, []); q.append(t); q[:] = [x for x in q if t - x < timedelta(minutes=5)]
        if len(q) == 10: hit("10 login failures in 5 min", t)
    if u.startswith("/files/") and u.endswith(".php"): hit("script in the upload folder", t)
for t, x in A:
    if "Accepted" in x and " from 172.16.20.5 " not in x: hit("deploy login from a new place", t)
    if "COMMAND" in x and "/var/log" in x: hit("sudo touches the logs", t)
for r, t in sorted(hits.items(), key=lambda x: x[1][0]): print(f"{t[0]:%m-%d %H:%M:%S}  {r:<30} x{len(t)}")
