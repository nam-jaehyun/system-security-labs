"""묶음마다 가장 작은 크래시 파일을 회귀 테스트로 복사한다. usage: pick.py 프로그램 크래시폴더 테스트폴더"""
import glob, re, shutil, subprocess, sys
prog, src, dst = sys.argv[1:]; best = {}
for f in glob.glob(src + '/crash-*'):
    err = subprocess.run([prog, f], capture_output=True, text=True, errors='replace').stderr
    m = re.search(r'src/(\S+?)\.c:(\d+)', err)
    if m and (m[2] not in best or len(open(f, 'rb').read()) < len(open(best[m[2]], 'rb').read())): best[m[2]] = f
for line, f in best.items(): shutil.copy(f, f'{dst}/line-{line}.cpn')
