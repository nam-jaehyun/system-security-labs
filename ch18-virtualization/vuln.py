"""CPU 취약점마다 커널이 보고하는 상태를 네 가지로 분류한다(읽기만 한다). usage: python3 vuln.py [-v]"""
import pathlib, sys, textwrap
KIND = {'Not affected': '해당 없음', 'Mitigation': '완화됨', 'Vulnerable': '취약함'}
rows = {}
for f in sorted(pathlib.Path('/sys/devices/system/cpu/vulnerabilities').iterdir()):
    s = f.read_text().strip()
    k = next((v for p, v in KIND.items() if s.startswith(p)), '알 수 없음')
    rows.setdefault(k, []).append((f.name, s))
for k in ('해당 없음', '완화됨', '취약함', '알 수 없음'):
    v = rows.get(k, [])
    if v: print(f'{k} {len(v)}개'); print(textwrap.fill(', '.join(n for n, _ in v), 84, initial_indent='  ', subsequent_indent='  '))
if '-v' in sys.argv:
    for n, s in rows.get('취약함', []) + rows.get('완화됨', []): print(f'{n:<24}{s[:64]}')
