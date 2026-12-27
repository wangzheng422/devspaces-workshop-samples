"""Run inside the tools container, after the web editor connects."""
import json,sys,time,hashlib
from pathlib import Path
items=json.loads(Path('/opt/order-catalog/extensions.lock.json').read_text())
wanted={x['id'].lower():x['version'] for x in items}
registry=Path('/checode/remote/extensions/extensions.json')
for row in items:
    path=Path('/opt/order-vsix')/(row['id']+'.vsix')
    if hashlib.sha256(path.read_bytes()).hexdigest()!=row['sha256']:sys.exit('Payload mismatch: '+row['id'])
for _ in range(60):
    if registry.exists():
        active={e['identifier']['id'].lower():e['version'] for e in json.loads(registry.read_text())}
        if all(active.get(k)==v for k,v in wanted.items()):break
    time.sleep(2)
else:
    print('Missing or different',[(k,v,active.get(k)) for k,v in wanted.items() if active.get(k)!=v] if registry.exists() else 'registry unavailable')
    sys.exit(1)
for name,version in sorted(wanted.items()):print(name,version)
pack=next(x for x in items if x['id']=='donjayamanne.python-extension-pack')
print('Direct members',sum(k.lower() in active for k in pack['members']),'of',len(pack['members']))
print('Optional Pylance present:', 'ms-python.vscode-pylance' in active)
