"""Check actual teaching inputs. The checks cannot establish a live cluster result."""
from pathlib import Path
import json,re,sys,tempfile,subprocess as sp
import yaml
sys.path.insert(0,'website')
from course import steps
labs=sorted(Path().glob('lab-??-*'))
assert len(labs)==10
for lang,readme in [('en','README.md'),('zh','README.zh-CN.md')]:
 all_steps=[s for lab in labs for s in steps(lab,readme)]
 assert len(set(all_steps))==len(all_steps)==33
 for lab in labs:
    seq=steps(lab,readme)
    chapter=(lab/readme).read_text()
    for path in seq:
        doc=path.read_text()
        assert path.read_text().splitlines()[0][2:] in chapter,path
        pages=re.findall(r'!\[[^\]]+\]\(([^)]+/slides/'+lang+r'/\d+\.jpg)\)',doc)
        assert pages,path
        for link in re.findall(r'!\[[^\]]+\]\(([^)]+)\)',doc):
            f=(path.parent/link).resolve()
            assert f.is_relative_to(Path.cwd()) and f.is_file(),f
        for line in doc.splitlines():
            assert not re.search(r'(?i)\bV[789]\b|历史观察|live-\d\d|\.mp4\b|\.webm\b|<video|\.srt\b|\.vtt\b',line),path
    assert set(json.loads((lab/'final-state/expected.json').read_text()))=={'lab','expected'}
 print(lang,len(all_steps),'steps with matching slide references')
eco=labs[3]/'ecosystem'
lock=json.loads((eco/'extensions.lock.json').read_text())
ids={x['id'] for x in lock}
assert len(ids)==len(lock)==12
for e in lock:
 assert re.fullmatch('[a-f0-9]{64}',e['sha256'])
 assert e['url'].startswith('https://open-vsx.org/api/') and e['url'].endswith('.vsix')
 assert set(e['dependencies']).issubset(ids)
pack=next(x for x in lock if x['id']=='donjayamanne.python-extension-pack')
assert len(pack['members'])==6 and set(pack['members'])<=ids
def tool(*args):
 return sp.check_output([sys.executable,eco/args[0],*args[1:]],text=True)
paths=yaml.safe_load(tool('config.py'))['data']['DEFAULT_EXTENSIONS'].split(';')
assert len(paths)==len(ids) and set(paths)=={'/opt/order-vsix/'+k+'.vsix' for k in ids}
with tempfile.TemporaryDirectory() as temp:
 e=Path(temp)/'before.json'
 obj=dict(metadata=dict(name='openvsx-server-extensions',namespace='openshift-devspaces',uid='lab',resourceVersion='23'),data={'extensions.list':'# empty'})
 e.write_text(json.dumps(obj))
 apply=json.loads(tool('catalog.py',e))
 restore=json.loads(tool('catalog.py',e,'restore'))
 assert apply[0]['value']=='23' and apply[-1]['value']['extensions.list']==tool('catalog.py')
 assert restore[1]['value']==tool('catalog.py') and restore[-1]['value']=='# empty'
 obj['data']['extensions.list']='example.other'
 e.write_text(json.dumps(obj))
 assert sp.run([sys.executable,eco/'catalog.py',e],capture_output=True).returncode!=0
print('Catalog version guard, membership, restore and occupied-catalog refusal passed')
