"""Package only the two declarative extensions. No npm install, activation code or network."""
from pathlib import Path
import json,base64,zipfile,hashlib,yaml
here=Path(__file__).resolve().parent
out=here.parents[1]/'.workshop'/'extensions'
out.mkdir(parents=True,exist_ok=True)
labels={'app.kubernetes.io/part-of':'che.eclipse.org','app.kubernetes.io/component':'workspaces-config','controller.devfile.io/mount-to-devworkspace':'true','controller.devfile.io/watch-configmap':'true'}
folder='/opt/training-extensions'
def cm(name,mode):
    annotations={'controller.devfile.io/mount-as':mode}
    if mode=='file':annotations['controller.devfile.io/mount-path']=folder
    return dict(apiVersion='v1',kind='ConfigMap',metadata=dict(name=name,namespace='openshift-devspaces',labels=labels,annotations=annotations))
files=cm('training-vsix','file')
files['binaryData']={}
for name,resource in [('order-snippets','orders.json'),('order-schema','schema.json')]:
    src=here/name
    m=json.loads((src/'package.json').read_text())
    assert m['name']==name and 'main' not in m and 'browser' not in m
    file=out/(name+'.vsix')
    manifest=f'''<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011">
<Metadata>
<Identity Language="en-US" Id="{name}" Version="{m['version']}" Publisher="{m['publisher']}"/>
<DisplayName>{m['displayName']}</DisplayName><Description>{m['description']}</Description>
<Properties><Property Id="Microsoft.VisualStudio.Code.Engine" Value="{m['engines']['vscode']}"/></Properties>
</Metadata>
<Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation>
<Dependencies/><Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/></Assets>
</PackageManifest>'''
    types='<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="json" ContentType="application/json"/><Default Extension="vsixmanifest" ContentType="text/xml"/></Types>'
    with zipfile.ZipFile(file,'w') as z:
        for key,value in [('extension.vsixmanifest',manifest),('[Content_Types].xml',types),('extension/package.json',(src/'package.json').read_bytes()),('extension/'+resource,(src/resource).read_bytes())]:
            z.writestr(zipfile.ZipInfo(key,(2026,1,1,0,0,0)),value,compress_type=zipfile.ZIP_DEFLATED)
    print(hashlib.sha256(file.read_bytes()).hexdigest(),file.name)
    files['binaryData'][file.name]=base64.b64encode(file.read_bytes()).decode()
env=cm('training-editor-env','env')
env['data']={'DEFAULT_EXTENSIONS':';'.join(folder+'/'+n for n in files['binaryData'])}
for obj in files,env:
    (out/(obj['metadata']['name']+'.yaml')).write_text(yaml.safe_dump(obj,sort_keys=False))
print(env['data']['DEFAULT_EXTENSIONS'])
