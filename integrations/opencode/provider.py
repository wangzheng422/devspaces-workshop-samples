"""One protected input and one fixed upstream. Never emit response bodies on errors."""
import json, os, re, urllib.request, urllib.error
from pathlib import Path
KEY=Path(os.environ['WORKSHOP_MODEL_KEY'])
MODEL='gpt-6-luna'
def connect(path,body=None):
    assert path in ('models','chat/completions')
    assert KEY.stat().st_mode & 0o077==0 and KEY.stat().st_uid==os.getuid() and not KEY.is_symlink()
    items=re.findall(r'''(?im)^\s*(?:export +)?(?:AIHUBMIX_API_KEY|OPENAI_API_KEY|API_KEY|key)\s*=\s*["']?(sk-[a-zA-Z0-9_-]+)''',KEY.read_text())
    if len(items)!=1:raise ValueError('check protected input format')
    req=urllib.request.Request('https://aihubmix.com/v1/'+path,data=body,headers={'Authorization':'Bearer '+items[0],'Content-Type':'application/json'})
    return urllib.request.build_opener(BlockRedirect()).open(req,timeout=100)
class BlockRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a):return None
if __name__=='__main__':
    with connect('models') as r:
        available=[m['id'] for m in json.load(r)['data']]
        print('HTTP',r.status,'candidate listed',MODEL in available)
        print('related models',[m for m in available if re.fullmatch('gpt-6[-a-z0-9.]*',m)][:12])
