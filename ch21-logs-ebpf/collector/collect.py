"""로그를 받아 줄마다 앞줄의 해시값을 이어 저장한다. 이 포트는 받기만 하고 지우거나 고치는 명령이 없다"""
import hashlib, os, socketserver, threading
P = '/logs/chain.log'
last = open(P).read().splitlines()[-1].split(' ', 1)[0] if os.path.exists(P) and os.path.getsize(P) else '0' * 64
lock = threading.Lock()      # 연결이 여러 개여도 한 줄씩 차례로 이어 적는다


class H(socketserver.StreamRequestHandler):
    def handle(self):
        global last
        for raw in self.rfile:
            line = raw.decode('utf-8', 'replace').strip()
            if not line: continue
            with lock, open(P, 'a') as f:
                last = hashlib.sha256((last + line).encode()).hexdigest()
                f.write(f'{last} {line}\n')


socketserver.ThreadingTCPServer(('', 6514), H).serve_forever()
