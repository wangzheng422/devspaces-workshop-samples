"""Read-only checks in the Code - OSS tools terminal after the background installation."""
import os,hashlib,json,subprocess,time
from pathlib import Path
root=Path('/projects/a')
tree=subprocess.check_output(['git','-C',str(root),'ls-tree','-r','--name-only','HEAD'],text=True).splitlines()
assert sorted(tree)==['Order.java','OrderTest.java','Preview.java','marker.txt','test.sh'],tree
print('Git HEAD',subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip())
data={'order-snippets':'9ec5094d486bd9a7688d667639e0b60b10b1101956197fd0039ca18dfaba32ff','order-schema':'9ea9655a282f98cc1c6c00b27a5d5ea04e1af76637ab642d4031d0dd2fbf7262'}
files=[Path('/opt/training-extensions',n+'.vsix') for n in data]
assert os.environ['DEFAULT_EXTENSIONS']==';'.join(map(str,files))
for p in files:
    assert hashlib.sha256(p.read_bytes()).hexdigest()==data[p.stem]
    print('Verified',p)
for attempt in range(45):
    registry=Path('/checode/remote/extensions/extensions.json')
    if registry.is_file():
        current={e['identifier']['id']:e['version'] for e in json.loads(registry.read_text())}
        if all(current.get('workshop-lab.'+k)=='1.0.0' for k in data):break
    time.sleep(2)
else:raise SystemExit('Inspect the Code - OSS startup log and the installed list.')
for name in data:print('Installed workshop-lab.'+name, '1.0.0')
