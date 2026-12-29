"""가상 사고의 흔적을 이미지에 넣는다(이미지를 만들 때 한 번). 넣는 것은 로그, 텍스트 파일, 이름을 바꾼 sleep뿐이다. 동작하는 악성 기능은 없다.
사고 과정(한국 시각): 12-20 23:41 관리자 페이지 탐색 → 23:58 manager 로그인 → 00:06 파일 업로드 → 00:07 웹 앱의 계정(deploy)으로 명령 실행 → 00:09 sudo로 숨은 폴더, 00:12 예약 작업, 00:15 접속 키, 00:21 새 서비스 → 01:10 회원 데이터 압축 → 01:18 외부로 전송 → 01:25 로그 삭제"""
import shutil
from lib import *
A, B, C2 = "203.0.113.50", "203.0.113.61", "203.0.113.77"; K1, K2 = open("/home/deploy/.ssh/authorized_keys").read(), key("backup")
# 흔적: 텍스트 파일이라 동작하지 않는다
put("/home/deploy/.ssh/authorized_keys", K1 + K2, "12-21 00:15:32", user="deploy", mode=0o600)
put("/srv/market/files/menu-07.php", "practice-marker-26: 실제라면 여기에 웹 셸이 있었을 파일. 이 파일에는 코드가 없다\n", "12-21 00:06:18", user="deploy")
put("/etc/cron.d/logrotate-daily", "*/10 * * * * deploy /usr/local/lib/.cache/update   # practice-marker-26\n", "12-21 00:12:44"); put("/usr/local/lib/.cache/update", "practice-marker-26: 실제라면 비콘을 보내는 프로그램이 있었을 파일. 실행되지 않는다\n", "12-21 00:12:20", mode=0o644, user="deploy")
put("/etc/systemd/system/net-helper.service", "# practice-marker-26\n[Service]\nExecStart=/usr/local/lib/.cache/net-helper\nUser=root\n[Install]\nWantedBy=multi-user.target\n", "12-21 00:21:05")
# 실행 중인 프로그램의 역할을 하는 파일: 이름만 바꾼 sleep
H = "/usr/local/lib/.cache/net-helper"; shutil.copy("/usr/bin/sleep", H); t = at("12-21 00:20:48").timestamp(); os.utime(H, (t, t)); subprocess.run(["chown", "deploy", "/usr/local/lib/.cache", H], check=True)
put("/home/deploy/.bash_history", "cd /srv/market\ngit status\nid\nsudo -l\nsudo cp /tmp/n /etc/systemd/system/net-helper.service\nsudo tar czf /tmp/.m.tgz /var/backups/members.sql\nrm -f /tmp/.m.tgz\nsudo sed -i /21.Dec/d /var/log/nginx/access.log\nsudo sed -i /2026-12-21/d /var/log/auth.log\n", "12-21 01:27:02", user="deploy", mode=0o600)
# 로그 1: 웹 로그 (서버)
W = []
def web(t, ip, m, u, c, n=0, ua="Mozilla/5.0"): W.append((t, f'{ip} - - [{t:%d/%b/%Y:%H:%M:%S +0900}] "{m} {u} HTTP/1.1" {c} {n or r.randrange(400, 9000)} "-" "{ua}"'))
for d in ("19", "20", "21"):
    for _ in range(400): h = r.gauss(14, 4) % 24; web(at(f"12-{d} 00:00:00") + timedelta(hours=h), f"198.51.100.{r.randrange(2, 220)}", "GET", r.choice(["/", "/order.php", "/cart.php", f"/files/menu-0{r.randrange(1, 7)}.jpg"]), 200)
    for i in range(3): web(at(f"12-{d} 09:0{i}:10"), "198.51.100.10", "POST", "/admin/login", 200 if i == 2 else 401)
t = at("12-20 23:41:03")
for u in ("/admin", "/backup", "/phpinfo.php", "/.git/config", "/files/"): web(t, A, "GET", u, 200 if u in ("/admin", "/files/") else 404, 180, "curl/8.5.0"); t += timedelta(seconds=4)
for i in range(37): web(at("12-20 23:50:00") + timedelta(seconds=13 * i), A, "POST", "/admin/login", 401, 60, "curl/8.5.0")
web(at("12-20 23:58:02"), A, "POST", "/admin/login", 200, 60, "curl/8.5.0"); web(at("12-21 00:06:18"), A, "POST", "/admin/upload.php", 200, 74, "curl/8.5.0")
for i, s in enumerate(("00:07:02", "00:09:15", "00:12:20", "00:12:44", "00:15:32")): web(at("12-21 " + s), A, "POST", "/files/menu-07.php", 200, r.randrange(40, 900), "curl/8.5.0")
W.sort(key=lambda x: x[0]); cut = [l for t, l in W if not at("12-21 00:00:00") <= t <= at("12-21 01:25:00")]        # 서버의 로그에서는 자정부터 1시 25분까지가 지워졌다
put("/var/log/nginx/access.log", "\n".join(cut) + "\n", "12-21 23:59:00")
# 로그 2: 인증 로그. 로그 서버에는 지워지기 전의 로그가 남아 있다
S = []
def auth(t, prog, msg): S.append((t, f"{t:%Y-%m-%dT%H:%M:%S+09:00} shop-1 {prog}: {msg}"))
for d in ("19", "20", "21"): t = at(f"12-{d} 10:02:00"); auth(t, "sshd[811]", "Accepted publickey for deploy from 172.16.20.5 port 50122 ssh2: ED25519 SHA256:build-1"); auth(t + timedelta(minutes=9), "sshd[811]", "Disconnected from user deploy 172.16.20.5 port 50122")
for t, ip in [(at(f"12-{d} 09:02:10"), "198.51.100.10") for d in ("19", "20", "21")] + [(at("12-20 23:58:02"), A)]: auth(t, "market[902]", f"admin login ok for manager from {ip}")      # 웹 앱이 남기는 관리자 로그인 기록
for s, c in (("00:09:15", "install -d -o deploy /usr/local/lib/.cache"), ("00:12:44", "cp /tmp/c /etc/cron.d/logrotate-daily")): auth(at("12-21 " + s), "sudo", "deploy : PWD=/srv/market/files ; USER=root ; COMMAND=/usr/bin/" + c)      # 웹 앱에서 실행한 명령이라 TTY가 없다
auth(at("12-21 00:19:40"), "sshd[2210]", f"Accepted publickey for deploy from {B} port 41022 ssh2: ED25519 SHA256:backup"); auth(at("12-21 00:21:05"), "sudo", "deploy : TTY=pts/1 ; PWD=/home/deploy ; USER=root ; COMMAND=/usr/bin/cp /tmp/n /etc/systemd/system/net-helper.service")
auth(at("12-21 01:10:22"), "sudo", "deploy : TTY=pts/1 ; PWD=/home/deploy ; USER=root ; COMMAND=/usr/bin/tar czf /tmp/.m.tgz /var/backups/members.sql"); auth(at("12-21 01:25:10"), "sudo", "deploy : TTY=pts/1 ; PWD=/home/deploy ; USER=root ; COMMAND=/usr/bin/sed -i /21.Dec/d /var/log/nginx/access.log"); auth(at("12-21 01:26:30"), "sudo", "deploy : TTY=pts/1 ; PWD=/home/deploy ; USER=root ; COMMAND=/usr/bin/sed -i /2026-12-21/d /var/log/auth.log"); auth(at("12-21 01:27:03"), "sshd[2210]", f"Disconnected from user deploy {B} port 41022"); S.sort(key=lambda x: x[0])
put("/var/log/auth.log", "\n".join(l for t, l in S if not at("12-21 00:00:00") <= t <= at("12-21 01:27:00")) + "\n", "12-21 23:59:00")
# 로그 서버의 로그: 실시간으로 전송한 웹 로그와 인증 로그, 방화벽의 외부 통신 로그
OUT = len(subprocess.run("tar czf - /var/backups/members.sql", shell=True, capture_output=True).stdout) + 6400; open("/outside/web.log", "w").write("\n".join(l for t, l in W) + "\n"); open("/outside/auth.log", "w").write("\n".join(l for t, l in S) + "\n")
F = [(at("12-19 00:00:00") + timedelta(hours=6 * i), "172.16.10.11", "172.16.30.8", 443, r.randrange(3000, 9000)) for i in range(12)] + [(at("12-21 00:20:00") + timedelta(minutes=10 * i), "172.16.10.11", C2, 443, 310) for i in range(196)] + [(at("12-21 01:18:09"), "172.16.10.11", B, 443, OUT)] + [(at("12-21 09:40:00") + timedelta(minutes=10 * i), "172.16.10.12", C2, 443, 310) for i in range(140)]
open("/outside/firewall.csv", "w").write("time,src,dst,port,bytes_out\n" + "".join(f"{t:%Y-%m-%d %H:%M:%S},{a},{b},{p},{n}\n" for t, a, b, p, n in sorted(F)))
