"""Capture scoped resource specs and actual PodMetrics, without env, secrets or payloads."""
from pathlib import Path
import json,subprocess,sys,time,re,datetime
def get(*args):
    return json.loads(subprocess.check_output(['oc','get',*args],timeout=50))
def identity(p):
    meta=p['metadata']
    return meta['namespace']+'/'+meta['name']
def snapshot():
    utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
    operators=get('co','-o','json')['items']
    problems=[p['metadata']['name'] for p in operators if any(c['type']=='Degraded' and c['status']=='True' for c in p['status']['conditions'])]
    nodes=get('node','-o','json')['items']
    assert len(nodes)==1
    node=nodes[0]['status']
    problems.extend(c['type'] for c in node['conditions'] if (c['type'].endswith('Pressure') and c['status']=='True') or (c['type']=='Ready' and c['status']!='True'))
    ws=get('dw','-A','-o','json')['items']
    statuses={identity(w):w.get('status',{}).get('phase') for w in ws if re.fullmatch(r'lab\d\d-devspaces',w['metadata']['namespace'])}
    metrics={identity(p):p for p in get('--raw=/apis/metrics.k8s.io/v1beta1/pods')['items']}
    rows=[]
    for p in get('pod','-A','-o','json')['items']:
        k=identity(p)
        ns,name=k.split('/')
        if p['status']['phase']=='Succeeded':continue
        label='ocp'
        if ns in ('openshift-devspaces','openshift-devworkspace-controller') or re.search(r'devworkspace|devspaces',name):label='platform'
        if ns=='openshell':label='tasks'
        if ns=='ds-workshop-lab5':label='services'
        if re.fullmatch(r'lab\d\d-devspaces',ns):label='workspace'
        if label!='ocp' and p['status'].get('reason')=='Evicted':problems.append(k)
        m=metrics.get(k,{})
        info={c['name']:c for c in p['status'].get('containerStatuses',[])}
        usage={c['name']:c['usage'] for c in m.get('containers',[])}
        for c in p['spec']['containers']:
            entry=info.get(c['name'],{})
            reason=entry.get('lastState',{}).get('terminated',{}).get('reason')
            if label!='ocp' and reason=='OOMKilled':problems.append(k)
            rows.append(dict(group=label,pod=k,uid=p['metadata']['uid'],container=c['name'],resources=c.get('resources',{}),
              usage=usage.get(c['name']),sample=m.get('timestamp'),window=m.get('window'),restarts=entry.get('restartCount'),last=reason))
    return dict(utc=utc,allocatable=node['allocatable'],phases=statuses,active=list(statuses.values()).count('Running'),containers=rows,problems=problems)
if __name__=='__main__':
    output=Path(sys.argv[1])
    output.mkdir(parents=True,exist_ok=False)
    duration=int(sys.argv[2])
    assert duration in (0,900)
    start=time.monotonic()
    for t in range(0,duration+1,60):
        time.sleep(max(0,start+t-time.monotonic()))
        data=snapshot()
        (output/f'{t:04}.json').write_text(json.dumps(data)+'\n')
        print(data['utc'],data['active'],len(data['containers']),data['problems'],flush=True)
        if data['problems']:raise SystemExit(2)
