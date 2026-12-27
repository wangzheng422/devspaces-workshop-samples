from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'environment'))
from channel import head,dependency
def manifest(csv,source='redhat-operators'):
    return {'status':{'catalogSource':source,'channels':[{'name':'stable','currentCSV':csv}]}}
ds='devspacesoperator.v3.32.0'
dwo='devworkspace-operator.v1.1.1'
assert head(manifest(ds))==ds and head(manifest(ds[:-1]+'1'))==ds[:-1]+'1'
def check(names):return dependency(manifest(dwo),ds,{'spec':{'clusterServiceVersionNames':names,'approval':'Manual'}})
assert check([dwo,ds])==dwo
for bad in [lambda:head(manifest('devspacesoperator.v3.29.1')),lambda:head(manifest(ds,'other')),lambda:check([ds]),lambda:check([ds,dwo,'other']),lambda:check([ds,dwo[:-1]+'2'])]:
    try:bad()
    except ValueError:continue
    raise AssertionError('unsafe plan')
print('PASS stable channel, version floor and dependency checks')
