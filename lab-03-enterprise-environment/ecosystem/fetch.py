"""Fetch the reviewed Open VSX archives at image build time, never in Git."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,zipfile

def verify(path,item):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=item['sha256']:
        raise SystemExit('SHA-256 mismatch for '+item['id'])
    with zipfile.ZipFile(path) as z:
        pkg=json.loads(z.read('extension/package.json'))
        if (pkg['publisher']+'.'+pkg['name']).lower()!=item['id'].lower() or pkg['version']!=item['version']:
            raise SystemExit('Unexpected VSIX package: '+item['id'])
        if not any(n.lower().startswith('extension/license') for n in z.namelist()):
            raise SystemExit('Review license for '+item['id'])
    print(item['id'],item['version'],'OK',flush=True)

if __name__=='__main__':
    folder=Path(sys.argv[1])
    folder.mkdir(exist_ok=True,parents=True)
    for item in json.loads(Path(__file__).with_name('extensions.lock.json').read_text()):
        name=item['id']
        if not re.fullmatch('[a-zA-Z0-9-]+[.][a-zA-Z0-9-]+',name) or not item['url'].startswith('https://open-vsx.org/api/'):
            raise SystemExit('Invalid package reference')
        file=folder/(name+'.vsix')
        if not file.exists():
            subprocess.run(['curl','-fsSL','--proto','=https','--retry','3','--max-time','120','-o',str(file),item['url']],check=True)
        verify(file,item)
