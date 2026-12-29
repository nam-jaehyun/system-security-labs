"""sudo 규칙을 한 줄씩 읽어 지나치게 넓은 규칙을 찾는다. usage: sudoers.py [파일]"""
import os, sys
EDIT = {"vim", "vi", "nano", "less", "more", "man", "find", "awk", "python3", "perl", "tar", "env", "bash", "sh"}
bad = 0
for l in open(sys.argv[1] if len(sys.argv) > 1 else "/etc/sudoers.d/market"):
    l = l.strip()
    if not l or l[0] == "#": continue
    who, rest = l.split(None, 1); cmd = rest.split(")", 1)[1].replace("NOPASSWD:", "").strip(); prog = cmd.split()[0]; why = []
    if cmd == "ALL": why.append("runs anything")
    else:
        if os.path.basename(prog) in EDIT: why.append("can open other files or a shell")
        if "*" in cmd: why.append("wildcard argument")
        paths = [p for p in (prog, os.path.dirname(prog)) if p and os.path.exists(p)]      # 프로그램과 그 디렉터리
        if any(os.stat(p).st_mode & 0o022 for p in paths): why.append("program is writable by others")
    if "NOPASSWD" in rest and why: why.append("no password")
    bad += bool(why); print(f"{'CHECK' if why else 'ok':<6}{who:<10}{cmd[:32]:<33}{', '.join(why)}")
print(f"to review: {bad}"); sys.exit(bad > 0)
