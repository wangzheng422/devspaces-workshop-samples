from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote,urljoin
import os,sys
prefix=os.environ.get('WORKSHOP_BASE_URL','/'+os.environ.get('GITHUB_REPOSITORY','wangzheng422/devspaces-workshop-samples').split('/')[1]+'/')
root=Path('website/build').resolve()
errors=[]
class Links(HTMLParser):
 def handle_starttag(self,tag,attrs):
    for k,v in attrs:
        if k not in ['src','href'] or not v or v.startswith(('https:','http:','#','data:','mailto:')):continue
        path=unquote(urlsplit(urljoin(prefix+f.relative_to(root).as_posix(),v)).path)
        if not path.startswith(prefix):errors.append((f.name,path));continue
        target=root/path[len(prefix):]
        if not (target.is_file() or (target/'index.html').is_file() or Path(str(target)+'.html').is_file()):errors.append((str(f.relative_to(root)),path))
files=list(root.rglob('*.html'))
assert len(files)>=201
for f in files:Links().feed(f.read_text())
if errors:print(len(errors),'broken',errors[:8]);sys.exit(1)
print('All static links under',prefix,'verified across',len(files),'pages.')
