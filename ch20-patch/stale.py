"""갱신한 뒤에도 메모리에 올린 이전 라이브러리를 쓰는 프로세스를 찾는다(root로 실행)"""
import pathlib
n = 0
for p in sorted(pathlib.Path('/proc').glob('[0-9]*'), key=lambda x: int(x.name)):
    try: maps = (p / 'maps').read_text(); cmd = (p / 'cmdline').read_text().replace('\0', ' ')
    except OSError: continue
    old = sorted({l.split()[5].split('/')[-1] for l in maps.splitlines() if l.endswith('(deleted)') and '.so' in l})
    if old: n += 1; print(f'pid {p.name}  {cmd[:34]}…  이전 파일: {", ".join(old)}')
print(f'재시작할 프로세스 {n}개')
