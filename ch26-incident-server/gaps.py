"""서버의 로그를 로그 서버의 사본과 비교해, 서버에서 사라진 줄이 어느 시간대인지 확인한다. usage: python3 gaps.py"""
from lib26 import auth, outside, text, web
for name, path, when in (("web.log", "/var/log/nginx/access.log", web), ("auth.log", "/var/log/auth.log", auth)):
    a, b = text(path), outside(name); here = set(a); lost = [l for l in b if l not in here]; t = [when(l)[0] for l in lost]
    print(f"{name:<9} server {len(a):5}   outside {len(b):5}   lost {len(lost):3}   {min(t):%m-%d %H:%M:%S} ~ {max(t):%H:%M:%S}")
