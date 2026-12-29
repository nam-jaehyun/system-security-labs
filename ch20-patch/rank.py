"""고칠 것에 기한을 붙인다. usage: python3 rank.py cvss | ours
cvss: CVSS 점수만 본다. ours: 악용이 확인됐는지(KEV), 외부에서 로그인 없이 접근할 수 있는지, 곧 악용될 가능성이 큰지(EPSS)를 함께 본다"""
import sys
from match import findings


def ours(f):
    reach = f['exposure'] == 'internet' and 'AV:N' in f['vector'] and 'PR:N' in f['vector']
    if f['kev']: return 3, 'KEV'
    if reach and float(f['epss']) >= 0.1: return 3, '외부에서 접근, EPSS 0.1 이상'
    if float(f['epss']) >= 0.1: return 14, 'EPSS 0.1 이상'
    if reach and float(f['cvss']) >= 7: return 14, '외부에서 접근, CVSS 7 이상'
    return 30, '정기 갱신'


def cvss(f):
    s = float(f['cvss']); return (3, 'Critical') if s >= 9 else (14, 'High') if s >= 7 else (30, 'Medium')


if __name__ == '__main__':
    rule = {'cvss': cvss, 'ours': ours}[sys.argv[1]]
    F = sorted(((*rule(f), f) for f in findings()), key=lambda x: (x[0], -float(x[2]['epss'])))
    print(f'due server package       cve             cvss epss  kev why')
    for day, why, f in F:
        print(f'{day:>2}d {f["server"]:<7}{f["package"]:<14}{f["cve"]:<16}{f["cvss"]:<5}{float(f["epss"]):<6.2f}{"KEV" if f["kev"] else "-":<4}{why}')
    fast = [f for d, _, f in F if d == 3]
    print(f'3일 안 {len(fast)}건 (KEV {sum(bool(f["kev"]) for f in fast)}/{sum(bool(f["kev"]) for *_, f in F)}), 14일 {sum(d == 14 for d, *_ in F)}건, 정기 {sum(d == 30 for d, *_ in F)}건')
