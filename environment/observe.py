"""Run at the cluster admin shell. Retain only selected synthetic facts."""
from pathlib import Path
import json,subprocess,sys,datetime,re
case,who,workspace,out=sys.argv[1:]
assert case in ('default','temporary','python','python-reuse','python-new','nodejs','remotes','git','team','template','resume','pilot','resources','resources-base','opencode','raw-editor')
assert re.fullmatch(r'lab(0[1-9]|1[0-9]|2[0-4])',who)
assert re.fullmatch('[a-z0-9-]+',workspace)
ns=who+'-devspaces'
def oc(*args):
    return subprocess.check_output(['oc','-n',ns,*args],timeout=45,text=True).strip()
dw=json.loads(oc('get','dw',workspace,'-o','json'))
assert dw['status']['phase']=='Running'
did=dw['status']['devworkspaceId']
pod,=[x for x in json.loads(oc('get','pod','-l','controller.devfile.io/devworkspace_id='+did,'-o','json'))['items'] if not x['metadata'].get('deletionTimestamp')]
assert any(x['type']=='Ready' and x['status']=='True' for x in pod['status']['conditions'])
containers=[c for c in pod['spec']['containers'] if c['name'] in ('tools','universal-developer-image')]
tool,=containers
toolname=tool['name']
image,=[s['imageID'] for s in pod['status']['containerStatuses'] if s['name']==toolname]
r=dict(case=case,at=datetime.datetime.now(datetime.timezone.utc).isoformat(),namespace=ns,workspace=workspace,uid=dw['metadata']['uid'],id=did,pod=pod['metadata']['uid'],container=toolname,imageID=image,requests=tool['resources'].get('requests'),limits=tool['resources'].get('limits'),storage=dw['spec']['template'].get('attributes',{}).get('controller.devfile.io/storage-type'),volumes=[v['persistentVolumeClaim']['claimName'] for v in pod['spec']['volumes'] if 'persistentVolumeClaim' in v])
def run(*args):return oc('exec',pod['metadata']['name'],'-c',toolname,'--',*args)
if case not in ('resources','resources-base','opencode'):
    directory=run('sh','-ec','for d in /projects/*;do if test -d "$d/.git";then echo "$d";fi;done')
    assert re.fullmatch('/projects/[a-zA-Z0-9_-]+',directory),directory
    r['head']=run('git','-C',directory,'rev-parse','HEAD')
    if case.startswith('python') or case in ('nodejs','remotes'):
        assert r['head']=='b8ad12d11b1d49e40c1c3fa04a81ff1fa2615d94'
        r['stack']=run('printenv','WORKSHOP_STACK')
        r['output']=run('node',directory+'/hello.js') if case=='nodejs' else run('python3',directory+'/hello.py')
    if case=='remotes':r['remoteNames']=run('git','-C',directory,'remote').splitlines()
else:
    r['containers']=[c['name'] for c in pod['spec']['containers']+pod['spec'].get('initContainers',[])]
    if case=='opencode':r['cli']=run('opencode','--version')
target=Path(out)
target.mkdir(parents=True,exist_ok=True)
with (target/(case+'.json')).open('x') as f:json.dump(r,f,indent=2)
print(json.dumps(r))
