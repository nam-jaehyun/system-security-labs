"""usage: path.py 계정   그 계정이 Domain Admins에 이어지는 경로를 속한 그룹을 따라 올라가며 보여 준다"""
import sys, runpy, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): A = runpy.run_path('/lab/audit.py')


def up(dn, trail):
    e = next(A['search']('(objectClass=*)', 'sAMAccountName', 'memberOf', base=dn, scope='base')); trail = trail + [e['sAMAccountName'][0]]
    if trail[-1] == 'Domain Admins': print(' -> '.join(trail)); return True
    return any([up(g, trail) for g in e.get('memberOf', []) if g.split(',')[0][3:] not in trail])


me = next(A['search'](f'(sAMAccountName={sys.argv[1]})', 'sAMAccountName'), None)
if not me: sys.exit('그런 계정이 없다')
up(me['dn'][0], []) or print(f'{sys.argv[1]}: Domain Admins로 이어지는 경로가 없다')
