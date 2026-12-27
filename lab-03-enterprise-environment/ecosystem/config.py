"""Render the classroom-wide editor configuration. Keep the lab-only packages optional."""
from pathlib import Path
import argparse,json,yaml
p=argparse.ArgumentParser()
p.add_argument('--with-examples',action='store_true')
a=p.parse_args()
items=json.loads(Path(__file__).with_name('extensions.lock.json').read_text())
ids=[x['id'] for x in items]
last=['ms-python.python','ms-python.debugpy','donjayamanne.python-extension-pack']
paths=['/opt/order-vsix/'+x+'.vsix' for x in ids if x not in last]+['/opt/order-vsix/'+x+'.vsix' for x in last]
if a.with_examples:
    paths.extend(['/opt/training-extensions/'+n+'.vsix' for n in ['order-snippets','order-schema']])
doc={'apiVersion':'v1','kind':'ConfigMap','metadata':{'name':'training-editor-env','namespace':'openshift-devspaces','labels':{'app.kubernetes.io/part-of':'che.eclipse.org','app.kubernetes.io/component':'workspaces-config','controller.devfile.io/mount-to-devworkspace':'true','controller.devfile.io/watch-configmap':'true'},'annotations':{'controller.devfile.io/mount-as':'env'}},'data':{'DEFAULT_EXTENSIONS':';'.join(paths)}}
print(yaml.safe_dump(doc,sort_keys=False,width=2048),end='')
