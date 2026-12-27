"""Offline rejection checks. Do not contact a cluster."""
import subprocess,sys,tempfile
from pathlib import Path
sys.path.insert(0,'environment')
import workshop
base=Path('environment/workshop.env.example').read_text()
with tempfile.TemporaryDirectory() as td:
    f=Path(td)/'inputs'
    f.write_text(base)
    assert workshop.parse(f)['PROFILE']=='developer'
    for bad in [base+'PROFILE=dedicated',base.replace('developer','typo'),base.replace('https://','http://'),base.replace('TOOLS_IMAGE=','TOOLS_IMAGE=image:latest'),base+'UNKNOWN=true']:
        f.write_text(bad)
        try:workshop.parse(f)
        except SystemExit:continue
        raise AssertionError('Expected invalid input rejection')
    for count in (2,5,20,30):
        p=subprocess.run([sys.executable,'lab-09-capacity-planning/bench.py',td,*map(str,range(1,count+1))],capture_output=True)
        assert p.returncode==2 and b'Select 1 or 10' in p.stderr
print('Invalid input rejected and class sizes constrained. Live installation pending.')
for bad in [['admin'],['lab01']*11,[]]:
    result=subprocess.run([sys.executable,'environment/prepare-seats.py',*bad],capture_output=True)
    assert result.returncode!=0 and b'appointed lab accounts' in result.stderr
