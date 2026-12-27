"""Patch only the empty managed classroom catalog using the file captured immediately before publishing."""
import json,sys
from pathlib import Path
here=Path(__file__).resolve().parent
items=json.loads((here/'extensions.lock.json').read_text())
ids={i['id'].lower() for i in items}
for x in items:
    missing={m.lower() for m in x['members']+x['dependencies']}-ids
    if missing-{'ms-python.vscode-pylance'}:sys.exit('Unresolved member: '+str(missing))
entries=''.join(x['id']+'@'+x['version']+'\n' for x in items)
def check_empty(obj):
    meta=obj['metadata']
    if (meta['name'],meta['namespace'])!=('openvsx-server-extensions','openshift-devspaces'):
        raise SystemExit('Select the managed Dev Spaces extensions ConfigMap')
    if obj.get('immutable') or set(obj.get('data') or {})-{'extensions.list'}:sys.exit('Unexpected catalog contents')
    value=(obj.get('data') or {}).get('extensions.list','')
    if any(l.strip() and not l.strip().startswith('#') for l in value.splitlines()):
        raise SystemExit('Catalog already populated. Ask the owner to merge and review additions.')
    return value
if __name__=='__main__':
    if len(sys.argv)==1:print(entries,end='')
    else:
        obj=json.loads(Path(sys.argv[1]).read_text())
        baseline=check_empty(obj)
        if len(sys.argv)==3 and sys.argv[2]=='restore':
            patch=[{'op':'test','path':'/metadata/uid','value':obj['metadata']['uid']},
                   {'op':'test','path':'/data/extensions.list','value':entries},
                   {'op':'replace','path':'/data/extensions.list','value':baseline}]
        elif len(sys.argv)==2:
            patch=[{'op':'test','path':'/metadata/resourceVersion','value':obj['metadata']['resourceVersion']},
                   {'op':'add','path':'/data','value':{'extensions.list':entries}}]
        else:sys.exit('Usage: catalog.py [baseline.json [restore]]')
        print(json.dumps(patch))
