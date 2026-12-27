"""Cross-check both Tekton inputs and version-pinned service references before a build."""
from pathlib import Path
import json,yaml,re
lock=json.loads(Path('environment/images.json').read_text())
base=Path('lab-03-enterprise-environment/image')
def inputs(kind,key):
 return {x['name']:x[key] for x in yaml.safe_load((base/kind).read_text())['spec']['params']}
p=inputs('pipeline.yaml','default')
assert p==inputs('pipelinerun.yaml','value')
assert p['BASE_IMAGE']=='registry.redhat.io/devspaces/udi-rhel9@'+lock['udi']['index']
assert p['IMAGE'].endswith('/enterprise-udi:'+lock['version'])
assert lock['udi']['index']!=lock['udi']['linux/amd64']
assert all(re.fullmatch('sha256:[0-9a-f]{64}',v) for v in lock['udi'].values())
assert next(yaml.safe_load_all(Path('environment/bootstrap.yaml').read_text()))['spec']['startingCSV']=='devspacesoperator.v'+lock['version']
for f in ['shared/services/service.yaml','lab-07-team-security/closed-api.yaml','lab-03-enterprise-environment/git-fixtures/server.yaml.in','integrations/orders/install.sh']:
 assert 'python-312@sha256:808aa8b97c56ff055beafc58f3bb37557ec422f97dcb78740434c04586d829a7' in Path(f).read_text()
print('PASS UDI index, Linux AMD64, pipeline, example CSV, tools tag, UBI references')
import tempfile,shutil,subprocess,sys,base64,hashlib
with tempfile.TemporaryDirectory() as tmp:
    folder=Path(tmp)/'lab-03-enterprise-environment/extensions'
    shutil.copytree(base.parent/'extensions',folder)
    subprocess.run([sys.executable,folder/'build.py'],check=True)
    work=Path(tmp)/'.workshop/extensions'
    files=yaml.safe_load((work/'training-vsix.yaml').read_text())
    env=yaml.safe_load((work/'training-editor-env.yaml').read_text())
    for name,data in files['binaryData'].items():
        assert base64.b64decode(data)==(work/name).read_bytes()
        assert hashlib.sha256((work/name).read_bytes()).hexdigest() in (folder/'check.py').read_text()
    assert env['data']['DEFAULT_EXTENSIONS'].split(';')==['/opt/training-extensions/order-snippets.vsix','/opt/training-extensions/order-schema.vsix']
