"""Resolve a Red Hat stable head once. Accept only its exact, catalog-listed DWO dependency."""
import json,re,subprocess
def version(csv):
    found=re.fullmatch(r'devspacesoperator\.v(\d+\.\d+\.\d+)',csv)
    if not found:raise ValueError('Unexpected Dev Spaces CSV')
    return found.group(1)
def channel(manifest,name):
    status=manifest['status']
    if status.get('catalogSource')!='redhat-operators' or status.get('catalogSourceNamespace','openshift-marketplace')!='openshift-marketplace':
        raise ValueError('Expected Red Hat catalog in openshift-marketplace')
    selected=[c for c in status['channels'] if c['name']==name]
    if len(selected)!=1:raise ValueError('No unique channel '+name)
    return selected[0]
def head(manifest):
    csv=channel(manifest,'stable')['currentCSV']
    if tuple(map(int,version(csv).split('.'))) < (3,32,0):
        raise ValueError('Stable predates 3.32.0. Check catalog freshness and OCP support.')
    return csv
def dependency(manifest,ds,plan):
    names=plan['spec']['clusterServiceVersionNames']
    dwo=[c for c in names if re.fullmatch(r'devworkspace-operator\.v\d+\.\d+\.\d+',c)]
    if len(dwo)!=1 or sorted(names)!=sorted([ds,dwo[0]]) or plan['spec']['approval']!='Manual':
        raise ValueError('Expected only selected Dev Spaces and DWO under manual approval')
    for c in manifest['status']['channels']:
        verified=channel(manifest,c['name'])
        if dwo[0] in [verified['currentCSV']]+[e['name'] for e in verified.get('entries',[])]:return dwo[0]
    raise ValueError('Dependency absent from Red Hat catalog')
def catalog(pkg):
    return json.loads(subprocess.check_output(['oc','-n','openshift-marketplace','get','packagemanifest',pkg,'-o','json'],timeout=45))
if __name__=='__main__':
    print('Dev Spaces stable',head(catalog('devspaces')))
    d=catalog('devworkspace-operator')
    for c in d['status']['channels']:print('DWO candidate',c['name'],channel(d,c['name'])['currentCSV'])
