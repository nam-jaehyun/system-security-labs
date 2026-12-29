"""서버 설정이 하늘마켓의 보안 설정 기준 여덟 가지에 맞는지 점검한다(고치지 않는다). usage: sudo python3 audit.py"""
import os, pwd, socket, stat, subprocess, sys
run = lambda *a: subprocess.run(a, capture_output=True, text=True).stdout
# -G는 실제로 적용될 sshd 설정을 보여 준다. -T와 달리 호스트 키가 없는 이미지에서도 된다(OpenSSH 9.3부터)
ssh = dict(l.split(' ', 1) for l in run('/usr/sbin/sshd', '-G').lower().splitlines() if ' ' in l)
# 비밀번호는 두 가지 인증 방식으로 받을 수 있다. 둘 다 꺼져 있어야 기준에 맞는다
pw = 'yes' if 'yes' in (ssh['passwordauthentication'], ssh['kbdinteractiveauthentication']) else 'no'
mode = lambda p: stat.S_IMODE(os.stat(p).st_mode)
umask = [l.split()[1] for l in open('/etc/login.defs') if l.startswith('UMASK')][0]
shell = {p.pw_name: p.pw_shell for p in pwd.getpwall()}
R = [('ssh-root', ssh['permitrootlogin'] == 'no', ssh['permitrootlogin']),
     ('ssh-password', pw == 'no', pw),
     ('ssh-tries', int(ssh['maxauthtries']) <= 4, ssh['maxauthtries']),
     ('no-telnet', not os.path.exists('/usr/bin/telnet'), 'installed' if os.path.exists('/usr/bin/telnet') else '-'),
     ('crontab-mode', mode('/etc/crontab') == 0o600, oct(mode('/etc/crontab'))[2:]),
     ('app-conf-mode', mode('/opt/market/app.conf') & 0o022 == 0, oct(mode('/opt/market/app.conf'))[2:]),
     ('umask', umask == '027', umask),
     ('tmpadmin', shell.get('tmpadmin', '-') in ('-', '/usr/sbin/nologin'), shell.get('tmpadmin', '-'))]
bad = [f'{n}={v}' for n, ok, v in R if not ok]
print(f'{socket.gethostname()}: {len(R) - len(bad)}/{len(R)}  ' + (' '.join(bad) or 'ok'))
