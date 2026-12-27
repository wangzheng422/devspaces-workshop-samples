"""One-shot workshop adapter inside a synthetic pod. Its stdin/stdout belong to the administrator."""
import base64,json,sys
from http.server import BaseHTTPRequestHandler,HTTPServer
class Local(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def do_POST(self):
        n=int(self.headers.get('Content-Length',0))
        if self.path!='/v1/chat/completions' or not 0<n<=240000:return self.send_error(400)
        print(base64.b64encode(self.rfile.read(n)).decode(),flush=True)
        status=int(sys.stdin.buffer.readline())
        if status!=200:return self.send_error(status)
        self.send_response(status)
        self.send_header('Content-Type','text/event-stream')
        self.end_headers()
        while True:
            line=sys.stdin.buffer.readline().strip()
            if not line:break
            self.wfile.write(base64.b64decode(line,validate=True))
            self.wfile.flush()
server=HTTPServer(('127.0.0.1',18321),Local)
server.timeout=150
server.handle_timeout=lambda:sys.exit(0)
print('adapter ready',flush=True)
for _ in range(10):
    server.handle_request()
