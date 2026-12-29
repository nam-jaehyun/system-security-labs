"""배포한 날의 서버를 만든다. 다 만든 뒤 해시 목록(기준선)을 로그 서버로 보낼 폴더에 둔다"""
from lib import *
# 평소의 파일
for n, t in (("order.php", "11-28 10:02:11"), ("cart.php", "11-28 10:02:11"), ("admin/index.php", "11-28 10:02:12"), ("admin/upload.php", "11-28 10:02:12")): put("/srv/market/" + n, f"<?php /* haneul market {n} */ ?>\n", t, user="deploy")
for i in range(1, 7): put(f"/srv/market/files/menu-{i:02d}.jpg", "practice picture %d\n" % i, f"12-{i + 9:02d} 11:{i * 7:02d}:00", user="deploy")
put("/etc/cron.d/market-report", "10 6 * * * deploy /usr/local/bin/market-report\n", "11-28 10:05:00"); put("/usr/local/bin/market-report", "#!/bin/sh\n# 매일 만드는 주문 보고서\n", "11-28 10:05:00", mode=0o755)
put("/etc/systemd/system/market.service", "[Service]\nExecStart=/usr/bin/php-fpm\nUser=deploy\n", "11-28 10:04:00")
K1 = key("deploy@build-1"); put("/home/deploy/.ssh/authorized_keys", K1, "11-28 10:01:00", user="deploy", mode=0o600)
put("/etc/sudoers.d/deploy", "deploy ALL=(ALL) NOPASSWD: ALL\n", "11-28 10:01:30", mode=0o440)
put("/var/backups/members.sql", "-- practice\n" + "".join(f"INSERT INTO members VALUES({i},'m{i:06d}','010-0000-{r.randrange(10**4):04d}');\n" for i in range(300000)), "12-20 03:00:10")
# 여기까지가 배포한 날의 상태다. 기준선을 적는다
listing("/outside/baseline.txt")
