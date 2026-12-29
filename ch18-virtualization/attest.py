"""원격 증명(Remote Attestation)의 흐름을 보여 주는 모형. 실제 CPU 대신 파이썬 객체가 서명한다
usage: python3 attest.py"""
import hashlib, json, os
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

H = lambda b: hashlib.sha256(b).hexdigest()


class Cpu:
    """서명 키는 칩 안에 있고, 운영체제나 클라우드 사업자가 꺼낼 수 없다고 본다"""
    def __init__(self, fw): self._k = Ed25519PrivateKey.generate(); self.pub = self._k.public_key(); self.fw = fw

    def quote(self, image, debug, report_data):
        body = json.dumps(dict(measurement=H(image), fw=self.fw, debug=debug, report_data=report_data), sort_keys=True).encode()
        return body, self._k.sign(body)


class Verifier:
    """하늘마켓의 검증 서버. 측정값의 기준을 갖고 있고, 통과하면 키를 보낸다"""
    def __init__(self, pub, good, min_fw): self.pub, self.good, self.min_fw, self.live = pub, good, min_fw, set()

    def challenge(self): n = os.urandom(16).hex(); self.live.add(n); return n

    def release(self, body, sig, nonce, chan):
        try: self.pub.verify(sig, body)
        except InvalidSignature: return '거절: 서명이 올바르지 않다'
        c = json.loads(body)
        if nonce not in self.live: return '거절: 보낸 적이 없거나 이미 사용한 난수다'
        self.live.discard(nonce)
        if c['report_data'] != H((nonce + chan).encode()): return '거절: 난수나 통신 키가 증거와 다르다'
        if c['measurement'] != self.good: return '거절: 이미지의 측정값이 기준과 다르다'
        if c['debug']: return '거절: 디버그 모드가 켜져 있다'
        if c['fw'] < self.min_fw: return f'거절: 펌웨어 버전이 기준보다 낮다 (버전 {c["fw"]}, 기준 {self.min_fw})'
        return '통과: DB 키를 보낸다'


IMG = b'haneul payment service v3'
cpu, old = Cpu(fw=7), Cpu(fw=4)
V, Vold = Verifier(cpu.pub, H(IMG), 6), Verifier(old.pub, H(IMG), 6)


def ask(name, v=V, c=cpu, img=IMG, debug=False, chan='vm-key', seen=None, reuse=None):
    n = v.challenge() if reuse is None else reuse[2]
    body, sig = c.quote(img, debug, H((n + chan).encode())) if reuse is None else reuse[:2]
    print(f'{name:<14}{v.release(body, sig, n, seen or chan)}'); return body, sig, n


ok = ask('normal')
ask('image changed', img=IMG + b' + backdoor')
ask('debug on', debug=True)
ask('old firmware', v=Vold, c=old)
ask('replayed', reuse=ok)
ask('other key', seen='middle-key')
b, s, n = cpu.quote(IMG + b'!', False, 'x') + (V.challenge(),)
print(f'{"edited report":<14}{V.release(b.replace(H(IMG + b"!").encode(), H(IMG).encode()), s, n, "vm-key")}')
