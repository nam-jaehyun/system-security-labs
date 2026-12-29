"""같은 프로그램을 300번 실행해 주소의 몇 비트가 바뀌는지 센다. usage: bits.py 프로그램"""
import subprocess, sys
runs = [subprocess.run([sys.argv[1]], capture_output=True, text=True).stdout.split() for _ in range(300)]
for i in range(0, 10, 2):
    v = [int(r[i + 1], 16) for r in runs]; diff = 0
    for x in v: diff |= x ^ v[0]
    print(f'{runs[0][i]:6} {len(set(v)):4} values, {diff.bit_count():3} bits change')
