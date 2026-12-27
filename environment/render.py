"""Create deterministic, read-only Git and Raw Devfile examples."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess
import tempfile
import yaml

root = Path(__file__).resolve().parents[1]
src = root / 'lab-03-enterprise-environment'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--origin', required=True)
parser.add_argument('--output', required=True,type=Path)
parser.add_argument('--image')
args = parser.parse_args()
if not re.fullmatch(r'https://[a-z0-9.-]+',args.origin):
    parser.error('Expected HTTPS host')
if args.image and not re.fullmatch(r'[a-z0-9./:_-]+@sha256:[a-f0-9]{64}',args.image):
    parser.error('Expected image pinned by SHA-256')
args.output.mkdir(parents=True,exist_ok=False)
import sys
sys.dont_write_bytecode = True
sys.path.insert(0,str(src/'git-fixtures'))
import render
import json
import base64

endpoint = {'name':'settlement','targetPort':8080,'exposure':'public','protocol':'https',
            'secure':True,'attributes':{'urlRewriteSupported':True}}
def spec(devfile):
    body=yaml.safe_load(devfile)
    containers=body.get('components') or body['spec']['devEnvironments']['defaultComponents']
    c=containers[0]['container']
    c.update(cpuRequest='1000m',cpuLimit='2500m',memoryRequest='2Gi',memoryLimit='5Gi',endpoints=[endpoint])
    return yaml.safe_dump(body,sort_keys=False)

files = {p.name:p.read_text() for p in sorted((root/'shared/applications/orders').iterdir()) if p.name in ('Order.java','Preview.java','OrderTest.java','test.sh')}
with tempfile.TemporaryDirectory() as tmp:
    work=Path(tmp)
    site=work/'site'
    stackdir=root/'lab-02-factory-url/examples'
    stackfiles={f.name:f.read_text() for f in stackdir.iterdir() if f.is_file() and f.suffix in ('.yaml','.js','.py')}
    stacks=render.publish_repo(work,site,'stacks',stackfiles)
    a=render.publish_repo(work,site,'a',dict(files,**{'marker.txt':'LAB5_A_NO_DEVFILE\n'}))
    team=spec((src/'git-fixtures/team.devfile.yaml').read_text())
    b=render.publish_repo(work,site,'b',dict(files,**{'.devfile.yaml':team}))
    instructions='Use only the settlement exercise files. Retain the refund case and all other tests. Return a patch for human review.\n'
    rev=render.publish_repo(work,site,'instructions',{'AGENTS.md':instructions})
    if args.image:
        raw=(src/'git-fixtures/enterprise.devfile.yaml.in').read_text()
        (site/'enterprise.devfile.yaml').write_text(spec(raw.replace('@GIT_BASE@',args.origin).replace('@A_REVISION@',a).replace('@IMAGE@',args.image)))
        patch=(src/'config/default-components.yaml.in').read_text().replace('@IMAGE@',args.image)
        (args.output/'components.yaml').write_text(spec(patch))
    bundle=render.archive_site(site)
    digest=hashlib.sha256(bundle).hexdigest()
    obj=render.configmap('lab5-sources',render.NAMESPACE,binaryData={'fixture.tgz':base64.b64encode(bundle).decode()})
    template=(src/'git-fixtures/server.yaml.in').read_text().replace('@BUNDLE_SHA256@',digest).replace('@ROUTE_HOST@','  host: '+args.origin[8:]+'\n')
    deploy,service,route=yaml.safe_load_all(template)
    pod=deploy['spec']['template']['spec']
    http=pod['containers'][0]
    http['command']=['python3','-B','/opt/ds07/git-service.py']
    http['volumeMounts'].append({'name':'server','mountPath':'/opt/ds07','readOnly':True})
    pod['volumes'].append({'name':'server','configMap':{'name':'ds07-readonly-git'}})
    (args.output/'sources.yaml').write_text(obj+'---\n'+yaml.safe_dump_all([deploy,service,route],sort_keys=False))
    agent=json.loads(render.configmap('lab5-agent-release','openshift-devspaces',data={'AGENTS.md':instructions,'REVISION':rev+'\n'}))
    agent['metadata'].update(yaml.safe_load((src/'config/agent-release-patch.yaml').read_text())['metadata'])
    (args.output/'agent.yaml').write_text(yaml.safe_dump(agent))
    pins={'stacks':stacks,'gitA':a,'gitB':b,'instructions':rev,'fixture':digest}
    (args.output/'pins.json').write_text(json.dumps(pins,indent=2)+'\n')
    print(json.dumps(pins))
