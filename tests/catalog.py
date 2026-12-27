"""Confirm that a missing pack member never becomes a successful offline result."""
from pathlib import Path
import json, tempfile, shutil, sys, subprocess
root=Path('lab-03-enterprise-environment/ecosystem')
with tempfile.TemporaryDirectory() as t:
    d=Path(t)
    shutil.copy(root/'catalog.py',d/'catalog.py')
    lock=json.loads((root/'extensions.lock.json').read_text())
    member=next(row for row in lock if row['id']=='donjayamanne.python-extension-pack')['members'][0]
    (d/'extensions.lock.json').write_text(json.dumps([row for row in lock if row['id']!=member]))
    r=subprocess.run([sys.executable,d/'catalog.py'],text=True,capture_output=True)
    assert r.returncode and 'Unresolved member' in r.stderr and member.lower() in r.stderr
    print('Missing direct member rejected:',member)
    shutil.copy(root/'extensions.lock.json',d/'extensions.lock.json')
    assert member in subprocess.check_output([sys.executable,d/'catalog.py'],text=True)
    print('Restored lock accepted')
