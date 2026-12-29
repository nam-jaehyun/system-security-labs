"""QEMU를 멈춘 상태로(-S) 실행해 장치 트리(info qtree)에서 가상 장치의 종류를 센다. 운영체제는 부팅하지 않는다. usage: python3 count.py vm/old.args …"""
import re, subprocess, sys
show = '-v' in sys.argv
for f in [a for a in sys.argv[1:] if a != '-v']:
    args = [w for l in open(f, encoding='utf-8') if not l.startswith('#') for w in l.split()]
    r = subprocess.run(['qemu-system-x86_64', *args, '-S', '-display', 'none', '-monitor', 'stdio'], input='info qtree\nquit\n', capture_output=True, text=True, timeout=60)
    dev = re.findall(r'dev: ([\w.\-]+)', r.stdout)
    if not dev: sys.exit(r.stderr[:400])
    kind = sorted(set(dev))
    print(f'{f:<14}가상 장치 {len(kind)}가지')
    if show: print('  ' + ', '.join(kind))
