"""해시 체인을 처음부터 다시 계산해 해시값이 맞지 않는 줄을 찾는다. usage: python verify.py [지울 줄 번호(시험용)]"""
import hashlib, sys
L = open('/logs/chain.log').read().splitlines()
if len(sys.argv) > 1: del L[int(sys.argv[1]) - 1]      # 읽어 온 사본에서만 지운다. 파일은 그대로다
prev = '0' * 64
for i, l in enumerate(L, 1):
    h, line = l.split(' ', 1)
    if hashlib.sha256((prev + line).encode()).hexdigest() != h: sys.exit(f'검증 실패: {i}번째 줄의 해시값이 다르다 ({line.split(" - - - ")[-1].strip()})')
    prev = h
print(f'검증 성공: {len(L)}줄, 마지막 해시값 {prev[:16]}')
