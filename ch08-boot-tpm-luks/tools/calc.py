#!/usr/bin/env python3
"""PCR 9를 직접 계산한다: 새 값 = SHA-256(현재 값 + 구성 요소의 해시)"""
import hashlib
sha = lambda b: hashlib.sha256(b).digest()
pcr = bytes(32)
for part in ('kernel', 'initrd'):
    pcr = sha(pcr + sha(open('/parts/' + part, 'rb').read())); print(f'{part:<8} {pcr.hex()[:16]}…')
