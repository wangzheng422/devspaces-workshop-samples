"""Stage Docusaurus inputs solely from the public workshop tree."""
from pathlib import Path
import os,shutil,re,json,tempfile
root=Path(__file__).resolve().parents[1]
os.chdir(root)
prefix=os.environ.get('WORKSHOP_BASE_URL','/'+os.environ.get('GITHUB_REPOSITORY','wangzheng422/devspaces-workshop-samples').split('/')[1]+'/')
assert re.fullmatch('/([A-Za-z0-9_.-]+/)*',prefix)
site=root/'website'
if Path('dist/.built').read_text()!='V9':raise SystemExit('Private classroom cannot be deployed. Run make site first.')
for name in ('lessons','public'):
    x=site/name
    if x.exists():
        assert (x/'.generated').is_file() and not x.is_symlink()
        x.rename(Path(tempfile.mkdtemp(dir='.workshop'))/name)
    x.mkdir()
    (x/'.generated').write_text('V9')
shutil.copytree('dist',site/'public/classroom')
labs=sorted(root.glob('lab-??-*'))
files={}
sidebar={}
for l in ('en','zh'):
    readme='README.md' if l=='en' else 'README.zh-CN.md'
    tree=[]
    tree.append(l+'-welcome')
    files[root/readme]=(l+'-welcome','/' if l=='en' else '/zh/')
    for i,lab in enumerate(labs):
        name=l+'-'+lab.name
        steps=[]
        files[lab/readme]=(name,'/'+l+'/'+lab.name+'/')
        for folder in [*sorted((lab/'steps').glob('*')),lab/'final-state']:
            ident=name+'-'+folder.name
            files[folder/readme]=(ident,'/'+l+'/'+lab.name+'/'+folder.name+'/')
            steps.append(ident)
        label=(lab/readme).read_text().splitlines()[0][2:]
        tree.append(dict(type='category',label=label,link=dict(type='doc',id=name),items=steps))
    for directory in sorted((root/'integrations').iterdir()):
        if not directory.is_dir() or not (directory/readme).is_file():continue
        key=l+'-integration-'+directory.name
        files[directory/readme]=(key,'/'+l+'/integrations/'+directory.name+'/')
        tree.append(key)
    sidebar[l]=tree
prefix='pathname:///'
for file,(ident,slug) in files.items():
    def ref(m):
        path=m[1]
        if path.startswith('https://'):return m.group()
        dest=(file.parent/path).resolve()
        if dest.name in ('README.md','README.zh-CN.md') and dest not in files:return ']('+prefix+'classroom/'+'-'.join(dest.parent.relative_to(root).parts) + ('-zh.html)' if dest.name=='README.zh-CN.md' else '-en.html)')
        if dest.suffix=='.md' and dest not in files:return ']('+prefix+'classroom/'+dest.relative_to(root).as_posix()+')'
        if dest.suffix=='.svg':return '](/classroom/'+dest.relative_to(root).as_posix()+')'
        if dest in files:return ']('+files[dest][0]+'.md)'
        assert (root/'dist'/dest.relative_to(root)).exists(),path
        return ']('+prefix+'classroom/'+dest.relative_to(root).as_posix()+')'
    text=re.sub(r'\]\(([^)]+)\)',ref,file.read_text())
    lang=ident[:2]
    if ident.endswith('-welcome'):
        text=text.replace('\n\n','\n\n'+('[生成器](%sclassroom/factory-zh.html) · [搜索](%sclassroom/zh.html)' if lang=='zh' else '[URL builder](%sclassroom/factory-en.html) · [Search](%sclassroom/index.html)')%(prefix,prefix)+'\n\n',1)
    if file.parent==labs[2]:
        text=text.replace('\n\n','\n\n['+('生成启动链接' if lang=='zh' else 'Build a Factory URL')+']('+prefix+'classroom/factory-'+lang+'.html)\n\n',1)
    if file.parent in labs:
        text+='\n\n['+('下载本章文件' if lang=='zh' else 'Download Lab ZIP')+']('+prefix+'classroom/'+file.parent.name+'.zip)\n'
    (site/'lessons'/(ident+'.md')).write_text('---\nid: '+ident+'\nslug: '+slug+'\n---\n\n'+text)
(site/'sidebars.js').write_text('module.exports = '+json.dumps(sidebar,ensure_ascii=False,indent=2)+';\n')
print(len(files),'Docusaurus pages')
