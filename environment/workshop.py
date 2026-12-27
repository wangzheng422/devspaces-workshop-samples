"""Dedicated SNO workflow. No AWS, SSH, identity secrets or preexisting platform mutations."""
import argparse, hashlib, json, os, re, secrets, shutil, subprocess as sp, sys, tempfile, time
from pathlib import Path
import yaml
import channel as catalog_versions
root=Path(__file__).resolve().parents[1]
os.chdir(root)
os.umask(0o077)
state=root/'.workshop'
ns='ds-workshop-lab5'
ds='openshift-devspaces'
ci='ds07-pipeline-operator'
lab=Path('lab-03-enterprise-environment')
def require(ok,why):
    if not ok:raise SystemExit(why)
def parse(path):
    env={}
    for line in path.read_text().splitlines():
        if not line.strip() or line.lstrip().startswith('#'):continue
        key,sep,value=line.partition('=')
        require(sep and key in ('PROFILE','API_SERVER','STORAGE_CLASS','TOOLS_IMAGE','APPROVE_PLANS','INGRESS_CA') and key not in env,'Unknown or duplicate field')
        env[key]=value.strip()
    require(env.get('PROFILE') in ('dedicated','developer'),'Select developer or dedicated')
    require(re.fullmatch(r'https://[\w.-]+(:\d+)?',env.get('API_SERVER','')),'Invalid API_SERVER')
    require(re.fullmatch('[a-z0-9.-]+',env.get('STORAGE_CLASS','')),'Invalid STORAGE_CLASS')
    require(not env.get('TOOLS_IMAGE') or re.fullmatch(r'[a-z0-9./:_-]+@sha256:[0-9a-f]{64}',env['TOOLS_IMAGE']),'Pin image by SHA-256')
    return env
def cmd(*args,body=None):
    return sp.check_output(list(map(str,args)),input=body,text=True,timeout=1250).strip()
def oc(*args,body=None):
    return cmd('oc',*args,body=body)
def get(kind,name='',project=''):
    args=(['-n',project] if project else [])+['get',kind]+([name,'--ignore-not-found'] if name else [])+['-o','json']
    return json.loads(oc(*args) or 'null')
def save():
    p=state/'resources.tmp'
    p.write_text(json.dumps(book,indent=2))
    p.replace(state/'resources.json')
def own(doc,project='',update=False):
    meta=doc.setdefault('metadata',{})
    name=meta['name']
    project=project or meta.get('namespace','')
    if project:meta['namespace']=project
    kind=doc['kind'].lower()
    if kind=='subscription':kind='subscriptions.operators.coreos.com'
    key='/'.join([project,kind,name])
    existing=get(kind,name,project)
    digest=hashlib.sha256(json.dumps(doc,sort_keys=True).encode()).hexdigest()
    meta.setdefault('labels',{})['workshop.example.org/run']=book['run']
    if existing:
        entry=book['objects'].get(key)
        require(entry and entry['uid']==existing['metadata']['uid'] and existing['metadata']['labels'].get('workshop.example.org/run')==book['run'],'Refusing foreign object '+key)
        if digest==entry['hash']:return existing
        require(update,'Input drift. Review before retry: '+key)
        meta['resourceVersion']=existing['metadata']['resourceVersion']
    data=json.loads(oc('replace' if existing else 'create','-f','-','-o','json',body=json.dumps(doc)))
    book['objects'][key]={'uid':data['metadata']['uid'],'hash':digest}
    save()
    print('Updated' if existing else 'Created',key,flush=True)
    return data
def resource(kind,name,project='',api='v1',**kwargs):
    return own(dict(apiVersion=api,kind=kind,metadata=dict(name=name),**kwargs),project)
def apply(path,project='',update=False):
    for obj in yaml.safe_load_all(Path(path).read_text()):
        if obj:own(obj,project,update)
def wait(desc,fn,seconds=900):
    end=time.monotonic()+seconds
    while time.monotonic()<end:
        value=fn()
        if value:return value
        time.sleep(5)
    raise SystemExit('Timeout: '+desc)
def operator(project,pkg,channel,version,expected):
    doc=json.loads(cmd(sys.executable,'environment/subscription.py',pkg,channel,version))
    own(doc,project)
    def check():
        if pkg=='devspaces' and 'dwo' not in book:
            sub=get('subscriptions.operators.coreos.com',doc['metadata']['name'],project)
            plan_name=sub.get('status',{}).get('installPlanRef',{}).get('name')
            if not plan_name:return False
            plan=get('installplan',plan_name,project)
            if not plan or not plan.get('spec',{}).get('clusterServiceVersionNames'):return False
            book['dwo']=catalog_versions.dependency(catalog_versions.catalog('devworkspace-operator'),version,plan)
            print('Resolved',version,book['dwo'],plan_name,flush=True)
            save()
        if pkg=='devspaces':expected[:]=[version,book['dwo']]
        installed=[get('csv',n,project) for n in expected]
        # OLM may offer the next upgrade while the selected version is starting.
        if all(installed):
            phases=[x.get('status',{}).get('phase') for x in installed]
            require('Failed' not in phases,'CSV failed: '+str(dict(zip(expected,phases))))
            return all(p=='Succeeded' for p in phases)
        sub=get('subscriptions.operators.coreos.com',doc['metadata']['name'],project)
        ref=sub.get('status',{}).get('installPlanRef',{}).get('name')
        if not ref:return False
        plan=get('installplan',ref,project)
        if not plan:return False
        spec=plan['spec']
        if spec.get('approved'):return False
        require(spec['approval']=='Manual' and sorted(spec['clusterServiceVersionNames'])==sorted(expected),'Unexpected approval plan '+ref)
        require(env.get('APPROVE_PLANS')=='true','Review '+ref+' in Console → Ecosystem → Installed Operators. Approve the pinned versions, then repeat make install.')
        patch=[dict(op='test',path='/metadata/uid',value=plan['metadata']['uid']),dict(op='test',path='/spec/clusterServiceVersionNames',value=spec['clusterServiceVersionNames']),dict(op='test',path='/spec/approved',value=False),dict(op='replace',path='/spec/approved',value=True)]
        print(oc('-n',project,'patch','installplan',ref,'--type=json','-p',json.dumps(patch)))
    wait(pkg,check)
def render(image=''):
    host='https://order-git.'+get('ingress.config.openshift.io','cluster')['spec']['domain']
    tmp=Path(tempfile.mkdtemp(dir=state))/'output'
    cmd(sys.executable,'environment/render.py','--origin',host,'--output',tmp,*(['--image',image] if image else []))
    pins=json.loads((tmp/'pins.json').read_text())
    for k in ['gitA','gitB','stacks','instructions']:
        require(pins[k]==book.setdefault(k,pins[k]),'Fixture drift: '+k)
    book['origin']=host
    save()
    apply(tmp/'sources.yaml',update=True)
    print(oc('-n',ns,'rollout','status','deploy/lab5-sources','--timeout=240s'))
    print('Input A',host+'/a.git','B',host+'/b.git','Stacks',host+'/stacks.git')
    return tmp
def install():
    current=catalog_versions.head(catalog_versions.catalog('devspaces'))
    require(book.setdefault('devspaces',current)==current,'Channel changed. Review the new stable release before continuing.')
    print('Selected Red Hat stable',current,flush=True)
    save()
    for project in (ns,ds):resource('Namespace',project)
    operator('openshift-operators','devspaces','stable',current,[current])
    if not env.get('TOOLS_IMAGE'):
        resource('Namespace',ci)
        resource('OperatorGroup','workshop-pipelines',ci,'operators.coreos.com/v1',spec={})
        operator(ci,'openshift-pipelines-operator-rh','latest','openshift-pipelines-operator-rh.v1.25.0',['openshift-pipelines-operator-rh.v1.25.0'])
    if env.get('INGRESS_CA'):
        cert=Path(env['INGRESS_CA']).read_text()
        require('BEGIN CERTIFICATE' in cert and 'PRIVATE KEY' not in cert,'Expected a public issuer certificate')
        own({'apiVersion':'v1','kind':'ConfigMap','metadata':{'name':'workshop-git-trust','labels':{'app.kubernetes.io/part-of':'che.eclipse.org','app.kubernetes.io/component':'ca-bundle'}},'data':{'ca.crt':cert}},ds)
    doc=yaml.safe_load(Path('lab-00-preparation/checluster.yaml').read_text())
    doc['spec']['devEnvironments']['storage']['perUserStrategyPvcConfig']['storageClass']=env['STORAGE_CLASS']
    if book.get('image'):
        doc['spec']['devEnvironments']['defaultComponents']=book['components']
    own(doc,ds)
    wait('Dev Spaces',lambda:get('checluster','devspaces',ds).get('status',{}).get('chePhase')=='Active')
    resource('ConfigMap','lab5-mirror-source',ns,data={'server.py':Path('shared/services/server.py').read_text()})
    apply('shared/services/service.yaml',ns)
    resource('ConfigMap','ds07-readonly-git',ns,data={'git-service.py':Path('shared/services/git-service.py').read_text()})
    render(book.get('image',''))
    print(oc('-n',ns,'rollout','status','deploy/lab5-mirror','--timeout=240s'))
    print('Capture the plain Git A baseline before make publish-tools.')
def console_build(run):
    # The instructor creates this object. Cleanup never adopts it.
    meta=run['metadata']
    meta['labels']={'workshop.example.org/run':book['run']}
    manifest=state/'run.yaml'
    manifest.write_text(yaml.safe_dump(run,sort_keys=False))
    print('Console → Import YAML → Create',manifest,flush=True)
    live=wait('Console creation',lambda:get('pipelinerun',meta['name'],ns),900)
    require(live['metadata'].get('labels',{}).get('workshop.example.org/run')==book['run'],'Unrelated run')
    spec=live['spec']
    for key in ('params','workspaces'):
        require(spec[key]==run['spec'][key],'Unexpected '+key)
    require(spec['pipelineRef']['name']==run['spec']['pipelineRef']['name'] and spec['taskRunTemplate']['serviceAccountName']=='pipeline','Unexpected pipeline or identity')
    return live['metadata']['uid']
def tools():
    image=env.get('TOOLS_IMAGE')
    if not image:
        lock=json.loads(Path('environment/images.json').read_text())
        runtime=get('checluster','devspaces',ds)['status']
        require(runtime['chePhase']=='Active' and runtime['cheVersion']==catalog_versions.version(book['devspaces'])==lock['version'],'No approved matching UDI for the installed service. Refresh the lock and manifests.')
        require(catalog_versions.head(catalog_versions.catalog('devspaces'))==book['devspaces'],'Catalog head changed since install')
        print('Matching Dev Spaces and UDI',lock['version'],flush=True)
        reg=get('configs.imageregistry.operator.openshift.io','cluster')['spec']
        require(reg['managementState']=='Managed' and reg.get('storage'),'Enable the integrated registry first or use a managed external TOOLS_IMAGE.')
        wait('buildah Task',lambda:get('task','buildah','openshift-pipelines'))
        wait('pipeline account',lambda:get('sa','pipeline',ns))
        apply(lab/'image/pipeline.yaml',ns)
        resource('ImageStream','enterprise-udi',ns,'image.openshift.io/v1',spec={})
        files={s:(lab/'image'/s).read_text() for s in ['Containerfile','managed-settings.json']}
        if os.environ.get('WITH_EDITOR_TOOLS')=='true':
            source=lab/'ecosystem'
            files['Containerfile']+='\n'+(source/'Containerfile.inc').read_text()
            for name in ['extensions.lock.json','fetch.py','check.py','order/package.json','order/package-lock.json','order/order.py','order/order.js','order/eslint.config.mjs','order/.prettierrc.json']:
                files[Path(name).name]=(source/name).read_text()
            print('Include pinned editor packages and the order exercise',flush=True)
        resource('ConfigMap','lab5-udi-source',ns,data=files)
        run=yaml.safe_load((lab/'image/pipelinerun.yaml').read_text())
        base=next(x for x in run['spec']['params'] if x['name']=='BASE_IMAGE')
        require(base['value']=='registry.redhat.io/devspaces/udi-rhel9@'+lock['udi']['index'],'Wrong UDI index')
        resource('ImageStream','ds07-udi-base',ns,'image.openshift.io/v1',spec={})
        if not get('istag','ds07-udi-base:3.32.1',ns):
            oc('-n',ns,'import-image','ds07-udi-base:3.32.1','--from='+base['value'],'--confirm','--reference-policy=local')
        sha=wait('base image import',lambda:(get('istag','ds07-udi-base:3.32.1',ns) or {}).get('image',{}).get('metadata',{}).get('name'),180)
        require(re.fullmatch('sha256:[0-9a-f]{64}',sha),'Malformed digest')
        require(sha==lock['udi']['linux/amd64'],'Wrong UDI platform digest')
        source=base['value']
        tag=get('istag','ds07-udi-base:3.32.1',ns)['tag']
        require(tag['from']['name']==source and tag['referencePolicy']['type']=='Local','Unexpected image source')
        if not source.endswith('@'+sha):
            query={'apiVersion':'image.openshift.io/v1','kind':'ImageStreamImport',
                   'metadata':{'name':'ds07-udi-list','namespace':ns},
                   'spec':{'import':False,'images':[{'from':{'kind':'DockerImage','name':source},
                            'importPolicy':{'importMode':'PreserveOriginal'}}]}}
            index=json.loads(oc('create','-f','-','-o','json',body=json.dumps(query)))['status']['images'][0]['image']
            require(source.endswith('@'+index['metadata']['name']),'Unexpected index digest')
            require(any(m['os']=='linux' and m['architecture']=='amd64' and m['digest']==sha
                        for m in index.get('dockerImageManifests',[])),'Expected linux/amd64 child manifest')
            print('Verified index',source,'linux/amd64',sha,flush=True)
        base['value']=f'image-registry.openshift-image-registry.svc:5000/{ns}/ds07-udi-base@{sha}'
        run['metadata']['name']='lab5-build-udi-3321-'+book['run']
        build_uid=console_build(run) if os.getenv('WORKSHOP_CONSOLE')=='true' else own(run,ns)['metadata']['uid']
        def result():
            live=get('pipelinerun',run['metadata']['name'],ns)
            require(live['metadata']['uid']==build_uid,'Run changed')
            st=live.get('status',{})
            cond=next((x for x in st.get('conditions',[]) if x['type']=='Succeeded'),{})
            require(cond.get('status')!='False','Build failed. Inspect PipelineRun logs.')
            if cond.get('status')=='True':return next(x['value'] for x in st['results'] if x['name']=='IMAGE_DIGEST')
        digest=wait('image build',result,1200)
        require(re.fullmatch('sha256:[0-9a-f]{64}',digest) and digest==get('istag','enterprise-udi:3.32.1',ns)['image']['metadata']['name'],'Unexpected image tag')
        image=f'image-registry.openshift-image-registry.svc:5000/{ns}/enterprise-udi@{digest}'
        apply(lab/'image/reader.yaml')
    require(not book.get('image') or image==book['image'],'Image changed. Review first.')
    tmp=render(image)
    apply(lab/'config/client-files.yaml')
    apply(tmp/'agent.yaml')
    che=get('checluster','devspaces',ds)
    require(che['metadata']['uid']==book['objects'][ds+'/checluster/devspaces']['uid'],'Cluster ownership mismatch')
    doc=yaml.safe_load(Path('lab-00-preparation/checluster.yaml').read_text())
    dev=doc['spec']['devEnvironments']
    dev['storage']['perUserStrategyPvcConfig']['storageClass']=env['STORAGE_CLASS']
    comps=yaml.safe_load((tmp/'components.yaml').read_text())['spec']['devEnvironments']['defaultComponents']
    old=che['spec']['devEnvironments'].get('defaultComponents')
    require(not old or old==comps,'Refusing to overwrite existing components')
    dev['defaultComponents']=comps
    if not old and os.getenv('WORKSHOP_CONSOLE')=='true':
        (state/'components.yaml').write_text((tmp/'components.yaml').read_text())
        print('Console → CheCluster → YAML → spec.devEnvironments → add defaultComponents from .workshop/components.yaml → Save',flush=True)
        def saved():
            live=get('checluster','devspaces',ds)
            require(live['metadata']['uid']==che['metadata']['uid'],'CheCluster changed')
            return live['spec']['devEnvironments'].get('defaultComponents')==comps
        wait('Console default components',saved,900)
    elif not old:
        patch=[dict(op='test',path='/metadata/resourceVersion',value=che['metadata']['resourceVersion']),dict(op='add',path='/spec/devEnvironments/defaultComponents',value=comps)]
        print(oc('-n',ds,'patch','checluster','devspaces','--type=json','-p',json.dumps(patch)))
    check=get('checluster','devspaces',ds)
    require(check['metadata']['uid']==che['metadata']['uid'] and check['spec']['devEnvironments'].get('defaultComponents')==comps,'Default components were not persisted')
    doc['metadata']['namespace']=ds
    book['objects'][ds+'/checluster/devspaces']['hash']=hashlib.sha256(json.dumps(doc,sort_keys=True).encode()).hexdigest()
    book.update(image=image,components=comps);save()
    print('Default for new projects',image)
def grant(project,name):
    require(book.get('image') and not env.get('TOOLS_IMAGE'),'Requires the workshop build')
    require(re.fullmatch('[a-z0-9-]+-devspaces',project) and re.fullmatch('[a-z0-9-]+',name),'Use PROJECT and WORKSPACE from Dashboard')
    obj=get('devworkspace',name,project)
    require(any(x.get('container',{}).get('image')==book['image'] for x in obj['spec']['template']['components']),'Not a workshop tools image')
    wid=obj['status']['devworkspaceId']
    require(re.fullmatch('workspace[a-f0-9]{16}',wid),'Unexpected workspace ID')
    sa=wid+'-sa'
    require(get('sa',sa,project),'Service account missing')
    resource('RoleBinding','read-'+wid,ns,'rbac.authorization.k8s.io/v1',roleRef={'apiGroup':'rbac.authorization.k8s.io','kind':'Role','name':'ds07-read-udi'},subjects=[{'kind':'ServiceAccount','name':sa,'namespace':project}])
    print('Reopen the original entry and inspect its tools imageID.')
def verify():
    obj=get('checluster','devspaces',ds)
    require(obj and obj['status']['chePhase']=='Active' and obj['status']['cheVersion']==catalog_versions.version(book['devspaces']),'Check the platform version or phase')
    for csv in [book['devspaces'],book['dwo']]:
        require(get('csv',csv,'openshift-operators')['status']['phase']=='Succeeded','CSV not ready: '+csv)
        print('Succeeded',csv)
    print('Runtime',obj['status']['cheVersion'],obj['status']['chePhase'])
    print(obj['status']['cheURL'])
    for n in ['lab5-sources','lab5-mirror']:
        require(get('deploy',n,ns)['status'].get('availableReplicas',0)>0,n+' is unavailable')
    require(get('route','lab5-sources',ns)['spec']['host']==book['origin'][8:],'Route changed')
    for name,key in [('a','gitA'),('b','gitB'),('stacks','stacks')]:
        address=book['origin']+'/'+name+'.git'
        flags=['-c','http.sslCAInfo='+env['INGRESS_CA']] if env.get('INGRESS_CA') else []
        require(cmd('git',*flags,'ls-remote',address,'refs/heads/main').split()[0]==book[key],'Wrong commit '+address)
        print('Verified Git',address,book[key])
    if book.get('image'):
        require(obj['spec']['devEnvironments']['defaultComponents'][0]['container']['image']==book['image'],'Default not applied')
        for n in ['lab5-client-files','lab5-client-env','lab5-agent-release']:
            require(get('cm',n,ds),'Missing '+n)
        print('Configured',book['image'])
def cleanup():
    require(os.getenv('CONFIRM_CLEANUP')==book['run'],'Check make status first, then CONFIRM_CLEANUP=<run ID> make cleanup')
    require(not json.loads(oc('get','devworkspace','-A','-o','json'))['items'],'Export work and remove exercise workspaces in Dashboard first')
    for key,entry in reversed(list(book['objects'].items())):
        project,kind,name=key.split('/')
        if kind in ['namespace','operatorgroup','subscriptions.operators.coreos.com']:continue
        obj=get(kind,name,project)
        if not obj:continue
        require(obj['metadata']['uid']==entry['uid'] and obj['metadata']['labels'].get('workshop.example.org/run')==book['run'],'Ownership changed: '+key)
        print(oc('-n',project,'delete',kind,name,'--wait=true','--timeout=240s'))
    print('Shared infrastructure, namespaces, OLM subscriptions, storage and user data retained. Restore S0 for a full reset.')
def main():
    global book,env
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices='doctor plan install publish-tools grant setup lab status verify cleanup'.split())
    for flag in ['lab','project','workspace']:parser.add_argument('--'+flag,default='')
    a=parser.parse_args()
    env=parse(Path('workshop.env') if Path('workshop.env').is_file() else Path('environment/workshop.env.example'))
    if a.action=='plan':
        print('Profile:',env['PROFILE'],'API:',env['API_SERVER'],'storage:',env['STORAGE_CLASS'])
        print('Dedicated only: namespaces, pinned manual subscriptions, CheCluster, sample Git and mirror. Additional step: publish-tools. No live changes.')
        return
    for tool in ['git','oc','jq','python3']:require(shutil.which(tool),'Missing '+tool)
    if a.action=='doctor':
        print('Local CLI tools present. No cluster changes.')
        if '.invalid' in env['API_SERVER']:print('Set workshop.env for cluster checks.');return
    require(Path('workshop.env').is_file() and '.invalid' not in env['API_SERVER'],'Set a real API_SERVER in workshop.env')
    require(oc('whoami','--show-server')==env['API_SERVER'],'API mismatch')
    if env['PROFILE']=='developer':
        require(a.action in ['doctor','status','verify','lab','setup'],'Developer mode never installs or changes shared resources')
        print(oc('whoami'),oc('project','-q'))
        print(oc('get','devworkspace'))
        if a.action in ['setup','lab']:print(lesson(a.lab))
        return
    cluster=get('clusterversion','version')
    require(cluster['status']['history'][0]['state']=='Completed' and cluster['status']['desired']['version']=='4.22.27','Dedicated lab expects a complete OCP 4.22.27 install')
    require(get('sc',env['STORAGE_CLASS']),'Storage class not found')
    require(oc('auth','can-i','create','namespaces')=='yes','Need classroom administrator')
    if a.action=='doctor':
        print('API, cluster version, storage and namespace permission OK')
        return
    state.mkdir(exist_ok=True)
    ledger=state/'resources.json'
    if ledger.exists():
        book=json.loads(ledger.read_text())
        require(book['cluster']==cluster['metadata']['uid'],'Different cluster. Use a clean checkout.')
    else:
        require(a.action=='install','Run make install first')
        for project in [ds,ns,ci]:require(not get('ns',project),'Existing platform or project detected: '+project)
        subscriptions=json.loads(oc('get','subscriptions.operators.coreos.com','-A','-o','json'))['items']
        require(not any(s['spec']['name'] in ['devspaces','devworkspace-operator','openshift-pipelines-operator-rh'] for s in subscriptions),'Existing subscriptions. Use developer mode.')
        book={'run':secrets.token_hex(6),'cluster':cluster['metadata']['uid'],'objects':{}}
        save()
    if a.action=='install':install()
    elif a.action=='publish-tools':tools()
    elif a.action=='grant':grant(a.project,a.workspace)
    elif a.action=='cleanup':cleanup()
    elif a.action=='verify':verify()
    elif a.action=='status':
        print('Run',book['run'])
        for key,entry in book['objects'].items():
            project,kind,name=key.split('/')
            obj=get(kind,name,project)
            print(key,'absent' if not obj else 'owned' if obj['metadata']['uid']==entry['uid'] else 'changed')
    else:
        print(lesson(a.lab))
        verify()
def lesson(n):
    require(re.fullmatch('0[0-9]',n),'Use LAB=00 to LAB=09')
    return next(root.glob('lab-'+n+'-*/README.md'))
if __name__=='__main__':main()
