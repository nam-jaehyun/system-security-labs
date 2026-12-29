"""도메인의 설정 실수 아홉 가지를 찾는다. 읽기만 하며, 로그인한 일반 사용자의 티켓으로도 실행된다."""
import subprocess, sys
BASE = 'DC=corp,DC=market,DC=example,DC=com'


def search(flt, *attrs, base=BASE, scope='sub'):
    out = subprocess.run(['ldapsearch', '-LLL', '-Q', '-Y', 'GSSAPI', '-o', 'ldif-wrap=no', '-H', 'ldap://dc1.corp.market.example.com',
                          '-b', base, '-s', scope, flt, *attrs], capture_output=True, text=True)
    if out.returncode: sys.exit('LDAP 오류: ' + out.stderr.strip().split('\n')[-1])
    import base64
    for block in out.stdout.split('\n\n'):
        e = {}
        for ln in block.split('\n'):
            k, sep, v = ln.partition(':')
            if not sep or ln.startswith('#'): continue
            v = base64.b64decode(v[2:]).decode('utf-8', 'replace') if v.startswith(':') else v.strip()
            e.setdefault(k, []).append(v)
        if 'dn' in e: yield e


name = lambda e: e['sAMAccountName'][0]
bit = lambda n: f'(userAccountControl:1.2.840.113556.1.4.803:={n})'      # 이 비트가 켜져 있는가
USER = '(objectCategory=person)(objectClass=user)(!' + bit(2) + ')'       # 사용하지 않는 계정은 뺀다
dom = next(search('(objectClass=*)', 'minPwdLength', 'lockoutThreshold', 'ms-DS-MachineAccountQuota', scope='base'))
num = lambda k: int(dom.get(k, ['0'])[0])
admins = [name(e) for e in search(f'(&{USER}(memberOf:1.2.840.113556.1.4.1941:=CN=Domain Admins,CN=Users,{BASE}))', 'sAMAccountName')]
spn = [name(e) for e in search(f'(&{USER}(servicePrincipalName=*)(!(sAMAccountName=krbtgt)))', 'sAMAccountName')]
CHECK = [
    ('admins', 'Domain Admins에 든 일반 계정', [a for a in admins if a not in ('Administrator', 'itops-adm') and a not in spn]),
    ('svc-admin', 'Domain Admins에 든 서비스 계정', [a for a in admins if a in spn]),
    ('no-expiry', '비밀번호가 만료되지 않는 서비스 계정', [name(e) for e in search(f'(&{USER}{bit(0x10000)}(servicePrincipalName=*))', 'sAMAccountName')]),
    ('rc4', 'AES를 지정하지 않은 서비스 계정', [name(e) for e in search(f'(&{USER}(servicePrincipalName=*)(!(sAMAccountName=krbtgt))(!(msDS-SupportedEncryptionTypes:1.2.840.113556.1.4.804:=24)))', 'sAMAccountName')]),
    ('no-preauth', '사전 인증을 끈 계정', [name(e) for e in search(f'(&{USER}{bit(0x400000)})', 'sAMAccountName')]),
    ('delegation', '제한 없는 위임을 켠 컴퓨터 (DC 제외)', [name(e) for e in search(f'(&(objectCategory=computer){bit(0x80000)}(!{bit(0x2000)}))', 'sAMAccountName')]),
    ('secret-text', '설명 속성에 비밀번호를 적은 계정', [name(e) for e in search(f'(&{USER}(|(description=*비밀번호*)(description=*password*)))', 'sAMAccountName')]),
    ('join', '일반 사용자의 컴퓨터 가입 허용', [f"한 사람당 {num('ms-DS-MachineAccountQuota')}대"] if num('ms-DS-MachineAccountQuota') else []),
    ('password', '약한 비밀번호 정책', [f"최소 {num('minPwdLength')}자, 계정 잠금 " + (f"{num('lockoutThreshold')}번" if num('lockoutThreshold') else '없음')] if num('minPwdLength') < 14 or not num('lockoutThreshold') else []),
]
bad = 0
for key, what, hit in CHECK:
    bad += bool(hit); print(f"{'NG' if hit else 'ok'}  {key:<12} {what}: {', '.join(hit) or '-'}")
print(f'점검 항목 {len(CHECK)}개 중 {bad}개를 고쳐야 한다')
