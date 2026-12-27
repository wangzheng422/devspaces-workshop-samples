"""Prepare one explicit subscription from the cluster's Red Hat catalog."""
import argparse,json,subprocess,sys
p=argparse.ArgumentParser()
p.add_argument('package',choices=['devworkspace-operator','devspaces','openshift-pipelines-operator-rh'])
p.add_argument('channel')
p.add_argument('csv')
a=p.parse_args()
raw=subprocess.check_output(['oc','-n','openshift-marketplace','get','packagemanifest',a.package,'-o','json'])
catalog=json.loads(raw)['status']
assert catalog['catalogSource']=='redhat-operators'
ch=next(c for c in catalog['channels'] if c['name']==a.channel)
if a.csv not in {ch['currentCSV'],*[e['name'] for e in ch.get('entries',[])]}:
    sys.exit('Requested CSV not listed for the selected channel')
doc={'apiVersion':'operators.coreos.com/v1alpha1','kind':'Subscription',
     'metadata':{'name':'ds07-'+a.package,'namespace':'openshift-operators','labels':{'app.kubernetes.io/part-of':'ds07'}},
     'spec':{'name':a.package,'source':'redhat-operators','sourceNamespace':'openshift-marketplace',
             'channel':a.channel,'startingCSV':a.csv,'installPlanApproval':'Manual'}}
print(json.dumps(doc))
