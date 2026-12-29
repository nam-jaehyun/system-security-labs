"""영수증 서비스. GET /receipt?no=1001 이면 영수증을 만들어 저장하고 돌려준다.
GET /probe 는 이 서비스가 할 수 있는 일을 직접 시험해 보여 준다(침해되면 공격자도 할 수 있는 일이다)."""
import ctypes, errno, http.server, mmap, os, socket, subprocess, urllib.parse
STORE = os.environ.get('STATE_DIRECTORY', '/var/tmp/receipt')

def attempt(name, f):
    try: f(); r = 'can'
    except OSError as e: r = 'blocked (' + (errno.errorcode.get(e.errno) or type(e).__name__) + ')'
    except Exception as e: r = 'blocked (' + type(e).__name__ + ')'
    return f'{name:28} {r}\n'

def write_etc():
    with open('/etc/receipt-test', 'w') as f: f.write('x')
    os.remove('/etc/receipt-test')
def outside():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as u: u.connect(('192.0.2.1', 9)); me = u.getsockname()[0]
    with socket.create_connection((me, 22), timeout=1): pass   # 127.0.0.1이 아닌 이 서버의 주소로 접속해 보고 바로 끊는다
def new_namespace():
    if ctypes.CDLL(None, use_errno=True).unshare(0x10000000): raise OSError(ctypes.get_errno(), 'unshare')
class Hidden(Exception): pass   # 오류가 난 것이 아니라 다른 프로세스가 목록에 보이지 않는다
def others():
    if sum(p.isdigit() for p in os.listdir('/proc')) < 5: raise Hidden

PROBES = [('read home key', lambda: open('/home/student/ch16/app/secret.key').read()), ('write /etc', write_etc),
          ('see other processes', others), ('leave 127.0.0.1', outside), ('new user namespace', new_namespace),
          ('writable + executable page', lambda: mmap.mmap(-1, 4096, prot=mmap.PROT_READ | mmap.PROT_WRITE | mmap.PROT_EXEC)),
          ('run a shell', lambda: subprocess.run(['/bin/sh', '-c', 'true'], check=True))]

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        u = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(u.query)
        if u.path == '/receipt':
            no = int(q.get('no', ['0'])[0]); text = f'하늘마켓 영수증 {no}번\n감귤 5kg 18,000원\n'
            os.makedirs(STORE, exist_ok=True); open(f'{STORE}/{no}.txt', 'w').write(text); code = 200
        elif u.path == '/probe': text = ''.join(attempt(*p) for p in PROBES); code = 200
        else: text = '없는 주소\n'; code = 404
        self.send_response(code); self.end_headers(); self.wfile.write(text.encode())
    def log_message(self, *a): pass
http.server.HTTPServer(('127.0.0.1', 8016), H).serve_forever()
