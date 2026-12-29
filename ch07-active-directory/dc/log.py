"""도메인 컨트롤러의 인증 로그에서 최근 것을 한 줄씩 보여 준다. usage: log.py 줄수"""
import re, sys
out = []      # UNREACHABLE는 "응답이 크니 TCP로 다시 요청하라"라는 줄이라 뺀다
for ln in open('/var/log/samba/ad.log', encoding='utf-8', errors='replace'):
    m = re.search(r'Auth: \[Kerberos KDC,(.*?)\] user \[.*?\]\\\[(.*?)\].*?status \[(.*?)\].*?remote host \[ipv4:(.*?):\d+\]', ln)
    if m and "UNREACHABLE" not in m[3]: out.append(f"{m[2].split('@')[0]:<10} {m[4]:<13} {m[3]}")
print('\n'.join(out[-int(sys.argv[1]):]))
