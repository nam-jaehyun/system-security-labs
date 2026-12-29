"""크래시 파일을 다시 실행해 보고, 크래시가 난 위치가 같은 것끼리 묶는다. usage: triage.py 프로그램 폴더"""
import collections, glob, re, subprocess, sys
prog, folder = sys.argv[1:]; groups = collections.defaultdict(list)
for f in sorted(glob.glob(folder + '/crash-*')):
    err = subprocess.run([prog, f], capture_output=True, text=True, errors='replace').stderr
    kind = re.search(r'ERROR: AddressSanitizer: (\S+)|runtime error: ([a-z -]+)', err)
    line = re.search(r'src/(\S+?\.c:\d+)', err)
    if kind: groups[(line[1] if line else '?', kind[1] or kind[2].strip())].append(f)
print(f'crash files {sum(map(len, groups.values()))}, groups {len(groups)}')
for (line, kind), fs in sorted(groups.items()):
    best = min(fs, key=lambda f: len(open(f, 'rb').read()))
    print(f'{line:13} {kind:24} x{len(fs):<4} smallest {len(open(best, "rb").read())} bytes')
