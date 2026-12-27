"""Single-purpose read-only API for the isolated settlement database fixture."""
import os
import sqlite3
import ssl
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from pathlib import Path
import sys

base=Path(os.environ['CREDENTIALS_DIRECTORY'])
db=Path(os.environ['RUNTIME_DIRECTORY'])/'orders.sqlite'
if not db.exists():
    with sqlite3.connect(db) as conn:
        conn.execute('create table orders(id text primary key, posted_cents integer)')
        conn.execute('insert into orders values(?,?)', ('DS-07',13001))

class OrderHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path!='/order/DS-07':
            self.send_error(404)
            return
        with sqlite3.connect('file:'+str(db)+'?mode=ro',uri=True) as conn:
            row=conn.execute('select id, posted_cents from orders where id=?',('DS-07',)).fetchone()
        data=('%s %d.%02d\n'%(row[0],row[1]//100,row[1]%100)).encode()
        self.send_response(200)
        self.send_header('Content-Type','text/plain')
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__=='__main__':
    ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.load_cert_chain(base/'server.crt',base/'server.key')
    server=ThreadingHTTPServer((sys.argv[1],9444),OrderHandler)
    server.socket=ctx.wrap_socket(server.socket,server_side=True)
    server.serve_forever()
