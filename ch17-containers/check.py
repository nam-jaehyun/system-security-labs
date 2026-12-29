"""컨테이너의 위험한 설정을 찾는다(읽기만 한다). usage: python3 check.py 컨테이너…"""
import json, subprocess, sys
SECRET = ('/etc', '/root', '/proc', '/sys', '/dev', '/boot', '/home', '/var/lib/docker', '/run', '/var/run')
RISKY = {'ALL', 'SYS_ADMIN', 'SYS_MODULE', 'SYS_PTRACE', 'SYS_RAWIO', 'DAC_READ_SEARCH', 'BPF', 'NET_ADMIN'}
bad = 0
for name in sys.argv[1:]:
    c = json.loads(subprocess.run(['docker', 'inspect', name], capture_output=True, check=True, text=True).stdout)[0]
    h, opt = c['HostConfig'], c['HostConfig'].get('SecurityOpt') or []
    user = c['Config'].get('User') or 'root'
    R = [('HIGH', h['Privileged'], 'privileged', '격리를 거의 모두 해제한다'),
         ('HIGH', h['PidMode'] == 'host', 'pid: host', '호스트의 프로세스가 모두 보인다'),
         ('HIGH', h['NetworkMode'] == 'host', 'network: host', '호스트의 네트워크를 함께 쓴다')]
    for m in c['Mounts']:
        s = m.get('Source', '')
        if s.endswith('docker.sock'): R.append(('HIGH', True, 'docker.sock', '도커에 무엇이든 시킬 수 있다'))
        elif m['Type'] == 'bind' and (s == '/' or any(s == p or s.startswith(p + '/') for p in SECRET)):
            R.append(('HIGH', True, 'mount ' + s, '호스트의 설정을 ' + ('고칠' if m['RW'] else '읽을') + ' 수 있다'))
    add = {x.upper().removeprefix('CAP_') for x in h.get('CapAdd') or []}
    R += [('HIGH', add & RISKY, 'cap_add', '위험한 Capability를 더했다'),
          ('MID', any('unconfined' in o for o in opt), 'unconfined', 'seccomp나 AppArmor를 껐다'),
          ('MID', user.split(':')[0] in ('root', '0'), 'user root', '컨테이너 안에서 root로 실행된다'),
          ('MID', 'ALL' not in [x.upper() for x in h.get('CapDrop') or []], 'capabilities', '쓰지 않는 Capability가 남아 있다'),
          ('MID', not any(o.startswith('no-new-privileges') and not o.endswith('false') for o in opt), 'new privileges', 'setuid로 권한을 높일 수 있다'),
          ('LOW', not h['ReadonlyRootfs'], 'writable root', '프로그램 파일을 바꿀 수 있다'),
          ('LOW', not h['Memory'], 'no memory limit', '호스트의 메모리를 모두 쓸 수 있다'),
          ('LOW', not (h.get('PidsLimit') or 0) > 0, 'no pids limit', '프로세스를 끝없이 만들 수 있다')]
    hit = [r for r in R if r[1]]; bad += len(hit)
    print(f'{name}: 위험한 설정 {len(hit)}개')
    for lv, _, k, why in hit: print(f'  {lv:<5}{k:<18}{why}')
sys.exit(bool(bad))
