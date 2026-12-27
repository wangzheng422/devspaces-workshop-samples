"""Real loopback Git, HTTP, Java and package tests. Never use a cluster or real credentials."""
from pathlib import Path
import os,subprocess as sp,sys,json,tempfile,shutil,importlib.util,threading,tarfile,base64,io,urllib.request as u,urllib.error,hashlib
from http.server import ThreadingHTTPServer
import yaml
root=Path(__file__).resolve().parents[1]
os.chdir(root)
def sh(*args,cwd=root,rc=0):
    p=sp.run(args,cwd=cwd,capture_output=True,text=True,timeout=90)
    assert p.returncode==rc,(args,p.returncode,p.stderr[-400:])
    return p.stdout
def load(name):
    f=importlib.util.spec_from_file_location(name,'shared/services/'+name+'.py')
    m=importlib.util.module_from_spec(f);f.loader.exec_module(m)
    return m
def serve(cls):
    server=ThreadingHTTPServer(('127.0.0.1',0),cls)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    return server,'http://127.0.0.1:'+str(server.server_port)
with tempfile.TemporaryDirectory() as d:
    t=Path(d)
    image='registry.example.invalid/workshop/tools@sha256:'+'1'*64
    for mode in ['before','after']:
        args=['python3','environment/render.py','--origin','https://git.example.invalid','--output',t/mode]
        if mode=='after':args.extend(['--image',image])
        sh(*args)
    pins=[json.loads((t/i/'pins.json').read_text()) for i in ['before','after']]
    assert all(pins[0][k]==pins[1][k] for k in ['gitA','gitB','stacks','instructions'])
    config,deploy,svc,route=yaml.safe_load_all((t/'after/sources.yaml').read_text())
    data=base64.b64decode(config['binaryData']['fixture.tgz'])
    assert hashlib.sha256(data).hexdigest()==pins[1]['fixture']
    with tarfile.open(fileobj=io.BytesIO(data)) as ar:ar.extractall(t/'repo',filter='data')
    git,url=serve(load('git-service').ReadOnlyGit);git.repo_root=t/'repo'
    for key,n in [('gitA','a'),('gitB','b'),('stacks','stacks'),('instructions','instructions')]:
        sh('git','clone','-q',url+'/'+n+'.git',t/n)
        assert sh('git','rev-parse','HEAD',cwd=t/n).strip()==pins[1][key]
    assert not list((t/'a').glob('*devfile*'))
    assert yaml.safe_load((t/'b/.devfile.yaml').read_text())['components'][0]['container']['env'][0]['value']=='team-owned'
    raw=yaml.safe_load(u.urlopen(url+'/enterprise.devfile.yaml').read())
    assert raw['projects'][0]['git']['checkoutFrom']['revision']==pins[1]['gitA'] and raw['components'][0]['container']['image']==image
    for stack in ['python','nodejs']:
        doc=yaml.safe_load((t/'stacks'/(stack+'.yaml')).read_text())
        assert doc['components'][0]['container']['env'][0]['value']==stack
        print(sh(*doc['commands'][0]['exec']['commandLine'].split(),cwd=t/'stacks').strip())
    print('Git A/B, stack, instructions, Raw OK',pins[1]['gitA'])
    src=t/'a'
    assert sh('bash','test.sh',cwd=src,rc=1).count('FAIL')==2
    order=src/'Order.java'
    order.write_text(order.read_text().replace('RoundingMode.DOWN','RoundingMode.HALF_UP'))
    assert sh('bash','test.sh',cwd=src).count('PASS')==5
    sh('python3','lab-08-ai-assisted-development/review.py',src)
    print(sh('python3','lab-04-java-development/rest_test.py',order))
    (src/'OrderTest.java').write_text('// changed')
    assert 'REJECT' in sh('python3','lab-08-ai-assisted-development/review.py',src,rc=1)
    print('2 failures -> 5 passes, altered tests rejected')
    print(sh('python3','lab-06-python-notebook/reconcile.py'))
    mirror=load('server')
    srv,url=serve(mirror.MirrorHandler)
    for path,(_,b) in mirror.routes.items():
        with u.urlopen(url+path,timeout=6) as f:assert f.read()==b and f.status==200
    try:u.urlopen(url+'/not-a-package',timeout=6);raise ValueError('expected 404')
    except urllib.error.HTTPError as e:assert e.code==404
    print(len(mirror.routes),'package paths verified and missing package rejected')
    git.shutdown();srv.shutdown()
for x in root.rglob('*.sh'):
    if not set(x.parts).intersection(['node_modules','.workshop','dist']):sh('bash','-n',x)
for x in root.glob('lab-*/*yaml'):list(yaml.safe_load_all(x.read_text()))
print('Offline checks complete. Cluster acceptance remains separate.')
