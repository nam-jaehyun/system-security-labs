"""하늘마켓 주문 서비스(실습용). /health 는 상태, 그 밖은 주문을 /tmp에 적는다"""
import http.server, os, socketserver


class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != '/health':
            with open('/tmp/orders.log', 'a') as f:
                f.write(self.path + '\n')
        self.send_response(200); self.end_headers()
        self.wfile.write(f'ok uid={os.getuid()}\n'.encode())

    def log_message(self, *a): pass


class S(socketserver.ThreadingMixIn, http.server.HTTPServer): pass


S(('0.0.0.0', 8000), H).serve_forever()
