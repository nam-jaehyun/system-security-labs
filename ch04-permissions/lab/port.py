"""80번 포트를 열고, /etc/shadow를 읽어 본다"""
import os, socket
def t(name, f):
    try: f(); print(f"  {name:<20}ok")
    except OSError as e: print(f"  {name:<20}{e.strerror}")
cap = next(l.split()[1] for l in open("/proc/self/status") if l.startswith("CapEff"))
print(f"uid={os.geteuid()} CapEff={cap}"); s = socket.socket()
t("open port 80", lambda: s.bind(("127.0.0.1", 80))); t("read /etc/shadow", lambda: open("/etc/shadow").close())
