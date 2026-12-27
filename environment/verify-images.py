"""Read the precise UDI provenance and workspace image on a dedicated test cluster."""
import json,re,sys
from pathlib import Path
import workshop as w
book=json.loads(Path('.workshop/resources.json').read_text())
lock=json.loads(Path('environment/images.json').read_text())
w.require(w.oc('whoami','--show-server')==w.parse(Path('workshop.env'))['API_SERVER'],'Wrong API')
w.require(w.get('clusterversion','version')['metadata']['uid']==book['cluster'],'Wrong cluster')
ns=sys.argv[1]
w.require(re.fullmatch('lab[0-9]{2}-devspaces',ns),'Synthetic project only')
server=w.get('checluster','devspaces',w.ds)
w.require(server['status']['cheVersion']==lock['version'],'Version mismatch')
ref=server['spec']['devEnvironments']['defaultComponents'][0]['container']['image']
tag=w.get('istag','ds07-udi-base:'+lock['version'],w.ns)
index=tag['tag']['from']['name'].split('@')[-1]
amd=tag['image']['metadata']['name']
w.require(index==lock['udi']['index'] and amd==lock['udi']['linux/amd64'],'Base target drift')
pr=w.get('pipelinerun','lab5-build-udi-3321-'+book['run'],w.ns)
w.require(pr['metadata']['labels']['workshop.example.org/run']==book['run'],'Wrong classroom')
w.require(next(x['value'] for x in pr['spec']['params'] if x['name']=='BASE_IMAGE').endswith('@'+amd),'Pipeline input drift')
result=next(x['value'] for x in pr['status']['results'] if x['name']=='IMAGE_DIGEST')
dest=w.get('istag','enterprise-udi:'+lock['version'],w.ns)['image']['metadata']['name']
pods=json.loads(w.oc('-n',ns,'get','pods','-l','controller.devfile.io/devworkspace_id','-o','json'))['items']
pod,=[x for x in pods if not x['metadata'].get('deletionTimestamp') and x['status']['phase']=='Running']
live=next(x['imageID'] for x in pod['status']['containerStatuses'] if x['name']=='tools' and x['ready'])
w.require(result==dest==live.split('@')[-1]==ref.split('@')[-1] and ref==book['image'],'Result, tag, default or imageID mismatch')
print('Runtime',lock['version'])
print('UDI index',index)
print('linux/amd64',amd)
print('PipelineRun',pr['metadata']['name'],pr['metadata']['uid'])
print('Enterprise tag',dest)
print('Workspace tools',live)
