"""Read-only cluster gate. Refuses any workshop pre-install or missing prerequisites."""
from pathlib import Path
import sys,json,os,subprocess as sp
sys.path.insert(0,'environment')
import workshop as w
env=w.parse(Path('workshop.env'))
w.require(env['PROFILE']=='dedicated' and '.invalid' not in env['API_SERVER'],'Configure dedicated lab')
w.require(w.oc('whoami','--show-server')==env['API_SERVER'],'Wrong target')
def items(*args):return json.loads(w.oc('get',*args,'-o','json'))['items']
def test(cond,desc):
    w.require(cond,'FAIL '+desc)
    print('PASS',desc)
test(w.oc('get','--raw=/readyz')=='ok','API readiness')
version=w.get('clusterversion','version')
test(version['status']['history'][0]['state']=='Completed' and version['status']['desired']['version']=='4.22.27','4.22.27')
nodes=items('nodes')
test(len(nodes)==1 and any(c['type']=='Ready' and c['status']=='True' for c in nodes[0]['status']['conditions']),'single ready node')
test(all(any(c['type']=='Available' and c['status']=='True' for c in r['status']['conditions']) and not any(c['type'] in ('Progressing','Degraded') and c['status']=='True' for c in r['status']['conditions']) for r in items('co')),'operator conditions')
test(w.get('sc',env['STORAGE_CLASS']) is not None,'storage class')
test(not any(s['spec']['name'] in ['devspaces','devworkspace-operator','openshift-pipelines-operator-rh'] for s in items('subscriptions.operators.coreos.com','-A')),'no target subscriptions')
test(not any(s['metadata']['name'].startswith(('devspacesoperator.','devworkspace-operator.','openshift-pipelines-operator-rh.')) for s in items('csv','-A')),'no target CSVs')
test(not any(s['metadata']['name'] in [w.ns,w.ds,w.ci,'openshell','workshop-restore-marker'] for s in items('ns')),'no lab namespaces')
test(not any(s.get('spec',{}).get('claimRef',{}).get('namespace','') in [w.ns,w.ds,'workshop-restore-marker'] for s in items('pv')),'no prior lab PV bindings')
test(not (w.state/'resources.json').exists(),'clean client state')
print('External storage, identity, DNS, recovery and browser checks remain separate.')
