"""시각을 정해 파일을 쓰는 함수와, 감시하는 폴더의 해시 목록"""
import gzip, hashlib, os, random, subprocess
from datetime import datetime, timedelta, timezone
KST = timezone(timedelta(hours=9)); r = random.Random(26); at = lambda s: datetime.strptime("2026-" + s, "%Y-%m-%d %H:%M:%S").replace(tzinfo=KST)
def put(path, text, when, mode=0o644, user="root"):
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "w").write(text); os.chmod(path, mode); subprocess.run(["chown", user, path], check=True); t = at(when).timestamp(); os.utime(path, (t, t))
key = lambda s: "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAI" + "".join(r.choice("abcdefghijkmnpqrstuvwxyz23456789") for _ in range(43)) + " " + s + "\n"
WATCH = ["/srv/market", "/etc/cron.d", "/etc/systemd/system", "/etc/sudoers.d", "/usr/local", "/home/deploy", "/var/backups"]; os.makedirs("/outside", exist_ok=True)
def listing(out):
    with open(out, "w") as f:
        for w in WATCH:
            for d, _, fs in sorted(os.walk(w)):
                for n in sorted(fs):
                    p = os.path.join(d, n)
                    if not os.path.islink(p): f.write(hashlib.sha256(open(p, "rb").read()).hexdigest() + "  " + p + "\n")
