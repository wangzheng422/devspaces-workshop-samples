"""Only run the authorized one-person or ten-person exercise. Derive seat IDs from ready workspaces."""
import argparse,json,subprocess,re,sys
from pathlib import Path
arg=argparse.ArgumentParser()
arg.add_argument('--users',type=int,choices=[1,10],required=True)
count=arg.parse_args().users
live=json.loads(subprocess.check_output(['oc','get','devworkspace','-A','-o','json']))['items']
seats=[]
for obj in live:
    if not obj['spec']['started']:continue
    ns=obj['metadata']['namespace']
    if obj['status']['phase']!='Running' or not re.fullmatch('lab[0-9]{2}-devspaces',ns):
        sys.exit('Unexpected active project')
    seats.append(int(ns[3:5]))
if len(seats)!=count or len(set(seats))!=count:sys.exit('Actual concurrent user count does not match request')
print('Verified concurrency',count,'synthetic accounts',seats,flush=True)
dest=Path('.workshop')/('one' if count==1 else 'ten')
subprocess.run([sys.executable,'lab-09-capacity-planning/bench.py',dest,*map(str,seats)],check=True)
print((dest/'01.json').read_text())
