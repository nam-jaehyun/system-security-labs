"""사용자별 파일 권한: 규칙대로 계산한 권한과 커널의 판정을 비교한다. usage: perm.py 파일 이름 …"""
import grp, os, pwd, subprocess, sys
f = sys.argv[1]; st = os.stat(f)
acl = [l.split("#")[0].strip().split(":") for l in subprocess.run(["getfacl", "-cpnE", f], capture_output=True, text=True).stdout.split()]
bits = lambda s: {c for c in s if c != "-"}
def pick(uid, gids):
    """커널이 적용하는 범주와 그 범주의 권한"""
    mask = next((bits(p) for t, _, p in acl if t == "mask"), set("rwx"))
    if uid == st.st_uid: return "owner", bits(next(p for t, q, p in acl if t == "user" and not q))
    for t, q, p in acl:
        if t == "user" and q and int(q) == uid: return "named user", bits(p) & mask
    hit = [bits(p) & mask for t, q, p in acl if t == "group" and (int(q) if q else st.st_gid) in gids]
    if hit: return "group", set().union(*hit)
    return "other", bits(next(p for t, q, p in acl if t == "other"))
def kernel(u, gids):
    r, w = os.pipe()
    if os.fork() == 0:
        os.setgroups(gids); os.setgid(u.pw_gid); os.setuid(u.pw_uid)
        os.write(w, "".join(c for c, m in (("r", os.R_OK), ("w", os.W_OK), ("x", os.X_OK)) if os.access(f, m)).encode() or b"-"); os._exit(0)
    os.wait(); return os.read(r, 9).decode()
print(f"{'user':<10}{'picked':<12}{'answer':<8}kernel")
for n in sys.argv[2:]:
    u = pwd.getpwnam(n); gids = os.getgrouplist(n, u.pw_gid); who, b = pick(u.pw_uid, gids)
    print(f"{n:<10}{who:<12}{''.join(c for c in 'rwx' if c in b) or '-':<8}{kernel(u, gids)}")
