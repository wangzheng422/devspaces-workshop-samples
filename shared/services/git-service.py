"""Read-only Git smart HTTP and one Raw template for the four synthetic repositories."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import re,os,subprocess
from urllib.parse import urlsplit

class ReadOnlyGit(BaseHTTPRequestHandler):
    def do_GET(self):
        url=urlsplit(self.path)
        if self.command=='GET' and url.path=='/enterprise.devfile.yaml':
            path=Path(self.server.repo_root if hasattr(self.server,'repo_root') else '/site')/'enterprise.devfile.yaml'
            if not path.is_file():
                return self.send_error(404)
            text=path.read_bytes()
            self.send_response(200)
            self.send_header('Content-Type','text/yaml')
            self.send_header('Content-Length',str(len(text)))
            self.end_headers()
            self.wfile.write(text)
            return
        if not re.fullmatch(r'/(a|b|stacks|instructions)\.git/(info/refs|git-upload-pack|HEAD)',url.path):
            return self.send_error(404)
        if url.query not in ('','service=git-upload-pack'):
            return self.send_error(403)
        count=int(self.headers.get('Content-Length','0'))
        if not 0<=count<=1048576:
            return self.send_error(413)
        env=dict(PATH=os.environ['PATH'],GIT_PROJECT_ROOT=str(getattr(self.server,'repo_root','/site')),GIT_HTTP_EXPORT_ALL='1',
                 PATH_INFO=url.path,QUERY_STRING=url.query,REQUEST_METHOD=self.command,
                 CONTENT_TYPE=self.headers.get('Content-Type',''),CONTENT_LENGTH=str(count),
                 HTTP_GIT_PROTOCOL=self.headers.get('Git-Protocol',''),REMOTE_ADDR=self.client_address[0])
        res=subprocess.run(['git','http-backend'],input=self.rfile.read(count),env=env,stdout=subprocess.PIPE,timeout=20)
        head,sep,body=res.stdout.partition(b'\r\n\r\n')
        if not sep:return self.send_error(502)
        headers=dict(h.split(': ',1) for h in head.decode().split('\r\n'))
        self.send_response(int(headers.pop('Status','200').split()[0]))
        for k,v in headers.items():self.send_header(k,v)
        if 'Content-Length' not in headers:self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    do_POST=do_GET
    def log_message(self,*args):pass

if __name__=="__main__":ThreadingHTTPServer(('0.0.0.0',8080),ReadOnlyGit).serve_forever()
