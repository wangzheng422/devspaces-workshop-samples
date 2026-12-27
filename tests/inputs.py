"""Regression checks for the clean candidate. No private controller paths or cloud credentials."""
from pathlib import Path
import os,subprocess,json,re,sys
root=Path(__file__).resolve().parents[1]
os.chdir(root)
for d in ['integrations','environment','lab-00-preparation','lab-06-python-notebook']:
 for p in Path(d).rglob('*'):
    if not p.is_file() or '__pycache__' in p.parts:continue
    s=p.read_text()
    if p.suffix=='.sh':subprocess.run(['bash','-n',p],check=True)
    if p.suffix=='.py':compile(s,str(p),'exec')
    assert not re.search(r'(?<![a-z0-9-])/home/[a-z0-9_-]+/|/srv/ds[0-9]+/|\.wzhlab\.top|i-[0-9a-f]{17}|192\.168\.231\.',s),p
    if 'integrations' in p.parts:assert not re.search('0\\.1\\.13|2\\.3\\.2',s),p
    if p.name.startswith('README') and p.parent.parent.name=='integrations':
        blocks=re.findall(r'```bash\n(.+?)\n```\n\n\*\*(?:示例输出|Example output).*?\n\n```text\n(.+?)\n```',s,re.S)
        assert len(blocks)==s.count('```bash')>0,p
        for c,o in blocks:
            assert '```' not in c+o,p
            subprocess.run(['bash','-n'],input=c,text=True,check=True)
print('PASS portable paths, approved versions, paired integration command examples')
