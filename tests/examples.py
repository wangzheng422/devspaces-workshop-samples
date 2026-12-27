"""Check the bilingual workshop source without invoking the documented commands."""
from pathlib import Path
import re,subprocess
root=Path(__file__).resolve().parents[1]
pages=[*root.glob('lab-*/steps/*/README.md')]
assert len(pages)==29
def pairs(path):
    s=path.read_text()
    snippets=re.findall(r'```bash\n(.+?)\n```\n\n\*\*(示例输出|Example output)[^\n]*\*\*\n\n```text\n(.+?)\n```',s,re.S)
    assert len(snippets)==s.count('```bash')>0,path
    for cmd,label,out in snippets:
        assert '```' not in cmd+out and out.strip() and 'https://devs\n' not in out,path
        assert label==('示例输出' if 'zh-CN' in path.name else 'Example output'),path
        subprocess.run(['bash','-n'],input=cmd,text=True,check=True)
    return [(c,o.replace('（正常静默）','(no output on success)')) for c,_,o in snippets]
count=0
for p in pages:
    en=pairs(p);zh=pairs(p.with_name('README.zh-CN.md'))
    assert en==zh,p
    count+=len(en)
    if p.parent.name=='03-verify-the-service-route':
        assert len(en)==3 and 'Verified Git' in en[0][1] and '.status.chePhase' in en[1][0] and 'Active' in en[1][1] and 'lab5-sources' in en[2][1]
for f in ['README.md','README.zh-CN.md','environment/registry.md','instructor/README.md','instructor/README.zh-CN.md','lab-08-ai-assisted-development/optional-sandbox.md']:pairs(root/f)
print(len(pages),'bilingual steps,',count,'command/output pairs in each language')
