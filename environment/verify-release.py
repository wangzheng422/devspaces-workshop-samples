"""Match the running service against Red Hat's catalog, the subscription and the two installed CSVs."""
from pathlib import Path
import json
import workshop as w
import channel
book=json.loads(Path('.workshop/resources.json').read_text())
def check(value,expected):
    w.require(value==expected,'Version/state mismatch: %s != %s'%(value,expected))
check(w.oc('whoami','--show-server'),w.parse(Path('workshop.env'))['API_SERVER'])
check(w.get('clusterversion','version')['metadata']['uid'],book['cluster'])
check(channel.head(channel.catalog('devspaces')),book['devspaces'])
for name in ('devspaces','dwo'):
    csv=w.get('csv',book[name],'openshift-operators')
    check(csv['status']['phase'],'Succeeded')
    print(name,csv['metadata']['name'],csv['spec']['version'],csv['status']['phase'])
sub=w.get('subscriptions.operators.coreos.com','ds07-devspaces','openshift-operators')
check(sub['status']['installedCSV'],book['devspaces'])
print('Subscription',sub['spec']['channel'],sub['status']['installedCSV'])
status=w.get('checluster','devspaces',w.ds)['status']
check(status['chePhase'],'Active')
check(status['cheVersion'],channel.version(book['devspaces']))
print('Runtime',status['cheVersion'],status['chePhase'],status['cheURL'])
pods=json.loads(w.oc('-n',w.ds,'get','pods','-o','json'))['items']
containers=[(p['metadata']['name'],c['name'],c['imageID']) for p in pods if not p['metadata'].get('deletionTimestamp') for c in p['status'].get('containerStatuses',[]) if c['ready']]
w.require(any(c[1]=='devspaces' for c in containers),'Dev Spaces server not ready')
for c in containers:print(*c)
