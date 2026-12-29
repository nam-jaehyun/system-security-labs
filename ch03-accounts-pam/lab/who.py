"""계정마다 UID, 로그인 셸, 비밀번호 상태, 그룹을 보여 준다"""
import grp, pwd, spwd
print(f"{'account':<10}{'uid':>6}  {'shell':<18}{'password':<10}groups")
for p in pwd.getpwall():
    if p.pw_name not in ("root", "daemon") and not (p.pw_uid >= 1000 and p.pw_name != "nobody") and p.pw_name != "report": continue
    h = spwd.getspnam(p.pw_name).sp_pwdp
    st = "none" if h in ("*", "!", "!*") else "locked" if h[0] == "!" else h.split("$")[1] + " hash"
    gs = sorted(g.gr_name for g in grp.getgrall() if p.pw_name in g.gr_mem)
    print(f"{p.pw_name:<10}{p.pw_uid:>6}  {p.pw_shell:<18}{st:<10}{' '.join(gs)}")
