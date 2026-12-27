"""Watch only named synthetic seats. Run from root instead of concurrent make grant jobs."""
import sys,time,re,json,subprocess
from pathlib import Path
import workshop as w
if not 1<=len(sys.argv[1:])<=10 or any(not re.fullmatch('lab[0-9][0-9]',u) for u in sys.argv[1:]):
    sys.exit('Specify one to ten appointed lab accounts, for example lab05 lab07 lab08')
env=w.parse(Path('workshop.env'))
w.require(env['PROFILE']=='dedicated' and not env.get('TOOLS_IMAGE'),'Dedicated internal registry only')
w.require(w.oc('whoami','--show-server')==env['API_SERVER'],'API mismatch')
w.env=env
w.book=json.loads((w.state/'resources.json').read_text())
w.require(w.get('clusterversion','version')['metadata']['uid']==w.book['cluster'],'Different cluster')
image=w.book.get('image')
w.require(image,'Wait for make publish-tools to finish and print Default for new projects.')
current=w.get('checluster','devspaces',w.ds)
w.require(current['status']['chePhase']=='Active' and current['spec']['devEnvironments'].get('defaultComponents')==w.book.get('components'),'Read back CheCluster defaultComponents and run make verify before importing Git.')
pending={u+'-devspaces' for u in sys.argv[1:]}
until=time.monotonic()+360
while pending and time.monotonic()<until:
    items=json.loads(w.oc('get','devworkspace','-A','-o','json'))['items']
    for o in items:
        m=o['metadata']
        ns=m['namespace']
        if ns not in pending or m.get('deletionTimestamp'):continue
        if not any(x.get('container',{}).get('image')==w.book['image'] for x in o['spec']['template']['components']):continue
        state=o.get('status',{})
        wid=state.get('devworkspaceId')
        failed=state.get('phase')=='Failed' and 'ImagePullBackOff' in state.get('message','')
        if not wid or not (o['spec'].get('started') or failed):continue
        if not w.get('sa',wid+'-sa',ns):continue
        w.grant(ns,m['name'])
        print(ns,m['name'],'Open again if the initial pull failed',flush=True)
        pending.remove(ns)
    if pending:time.sleep(1)
if pending:sys.exit('No matching seat: '+', '.join(sorted(pending)))
