"""Compare the installed Extension Pack manifest with this user's editor registry."""
import json
from pathlib import Path
from sys import exit
base=Path('/checode/remote/extensions')
registry=json.loads((base/'extensions.json').read_text())
versions={r['identifier']['id'].lower():r['version'] for r in registry}
key='donjayamanne.python-extension-pack'
if key not in versions:exit('Install the Python Extension Pack first')
package=json.loads((base/(key+'-'+versions[key])/'package.json').read_text())
members=package['extensionPack']
missing=[m for m in members if m.lower() not in versions]
print(key,versions[key])
print('Direct members',len(members)-len(missing),'of',len(members))
for m in missing:print('Missing',m)
exit(1 if missing else 0)
