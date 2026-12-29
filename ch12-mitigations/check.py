"""실행 파일에 남은 보호 기능의 표시를 읽는다. usage: check.py 파일…            표로 출력한다
                                check.py --need pie,nx 파일…  빠진 것이 있거나 점검할 수 없는 파일이면 실패(종료 코드 1)
                                check.py --count 파일…        켜진 파일 수를 센다"""
import os, re, subprocess, sys
COLS = ('pie', 'nx', 'relro', 'canary', 'fortify', 'cet')

def look(path):
    out = subprocess.run(['readelf', '-W', '-h', '-l', '-d', '-n', '--dyn-syms', path], capture_output=True, text=True).stdout
    if 'INTERP' not in out: return None                       # 실행 파일이 아니거나 정적 링크
    stack = re.search(r'GNU_STACK.*?0x\w+ 0x\w+ 0x\w+ 0x\w+ 0x\w+ (\S+(?: \S)?)\s+0x', out)
    relro = 'GNU_RELRO' in out
    now = re.search(r'\(BIND_NOW\)|\(FLAGS(?:_1)?\).*NOW', out)
    return dict(pie='yes' if re.search(r'Type:\s+DYN', out) else 'NO',
                nx='yes' if stack and 'E' not in stack[1] else 'NO',
                relro=('full' if now else 'part') if relro else 'NO',
                canary='yes' if '__stack_chk_fail' in out else 'NO',
                fortify='yes' if re.search(r'__\w+_chk\b', out) else 'NO',
                cet='yes' if 'SHSTK' in out and 'IBT' in out else 'NO')

args = sys.argv[1:]; need = []; count = False
if args[:1] == ['--need']: need = args[1].split(','); args = args[2:]
if args[:1] == ['--count']: count = True; args = sorted({os.path.realpath(a) for a in args[1:]})
rows = [(p, r) for p in args if (r := look(p))]
if count:
    for c in COLS: print(f'{c:8} {sum(r[c] in ("yes", "full") for _, r in rows):4} / {len(rows)}')
    sys.exit()
if not need:
    print(f'{"file":18}' + ''.join(f'{c:9}' for c in COLS))
    for p, r in rows: print(f'{p:18}' + ''.join(f'{r[c]:9}' for c in COLS))
    sys.exit()
bad = 0
for p in args:
    r = look(p); miss = [c for c in need if r[c] not in ('yes', 'full')] if r else ['점검할 수 없는 파일']
    bad += bool(miss); print(f'{"FAIL" if miss else "ok":5}{p:18}{" ".join(miss)}')
sys.exit(bad > 0 or not args)
