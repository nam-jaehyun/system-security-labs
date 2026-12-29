"""서버의 패키지 목록과 취약점 데이터를 비교해 고칠 것을 찾는다. usage: python3 match.py [서버…]"""
import csv, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).parent
ADV = list(csv.DictReader(open(HERE / 'data/advisories.csv', encoding='utf-8')))
older = lambda a, b: subprocess.run(['dpkg', '--compare-versions', a, 'lt', b]).returncode == 0


def servers():
    for f in sorted((HERE / 'servers').glob('*.txt')):
        rows = [l.split() for l in f.read_text().splitlines() if l and l[0] != '#']
        yield f.stem, rows[0][1], dict(rows[1:])


def findings():
    """수정 버전보다 낮은 것만. 버전의 앞뒤는 배포판의 규칙(dpkg)으로 비교한다"""
    for name, exposure, pk in servers():
        for a in ADV:
            if a['package'] in pk and older(pk[a['package']], a['fixed']):
                yield dict(a, server=name, exposure=exposure, have=pk[a['package']])


if __name__ == '__main__':
    F = list(findings())
    for name, exposure, pk in servers():
        mine = [f for f in F if f['server'] == name]
        print(f'{name:<8}{exposure:<10}패키지 {len(pk)}개, 고칠 것 {len(mine)}건')
        if name in sys.argv[1:]:
            for f in mine: print(f'  {f["cve"]:<16}{f["have"]:<27}< {f["fixed"]}')
    print(f'모두 {len(F)}건')
