"""Stage Docusaurus inputs solely from the public workshop tree."""
from pathlib import Path
from course import steps as ordered
import os,shutil,re,json,tempfile
root=Path(__file__).resolve().parents[1]
os.chdir(root)
prefix=os.environ.get('WORKSHOP_BASE_URL','/'+os.environ.get('GITHUB_REPOSITORY','wangzheng422/devspaces-workshop-samples').split('/')[1]+'/')
assert re.fullmatch('/([A-Za-z0-9_.-]+/)*',prefix)
site=root/'website'
if Path('dist/.built').read_text()!='public':raise SystemExit('Private classroom cannot be deployed. Run make site first.')
for name in ('lessons','public'):
    x=site/name
    if x.exists():
        assert (x/'.generated').is_file() and not x.is_symlink()
        x.rename(Path(tempfile.mkdtemp(dir='.workshop'))/name)
    x.mkdir()
    (x/'.generated').write_text('public')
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
        for f in [*ordered(lab,readme),lab/'final-state'/readme]:
            folder=f.parent
            if folder.parent.name=='integrations':
                ident=l+'-integration-'+folder.name
                slug='/'+l+'/integrations/'+folder.name+'/'
            else:
                ident=name+'-'+folder.name
                slug='/'+l+'/'+lab.name+'/'+folder.name+'/'
            files[f]=(ident,slug)
            steps.append(ident)
        label=(lab/readme).read_text().splitlines()[0][2:]
        tree.append(dict(type='category',label=label,link=dict(type='doc',id=name),items=steps))
    sidebar[l]=tree
prefix='pathname:///'
for file,(ident,slug) in files.items():
    def ref(m):
        path=m[1]
        if path.startswith('https://'):return m.group()
        dest=(file.parent/path).resolve()
        if dest.name in ('README.md','README.zh-CN.md') and dest not in files:return ']('+prefix+'classroom/'+'-'.join(dest.parent.relative_to(root).parts) + ('-zh.html)' if dest.name=='README.zh-CN.md' else '-en.html)')
        if dest.suffix=='.md' and dest not in files:return ']('+prefix+'classroom/'+dest.relative_to(root).as_posix()+')'
        if dest.suffix in ('.svg','.jpg','.png'):return '](/classroom/'+dest.relative_to(root).as_posix()+')'
        if dest in files:return ']('+files[dest][0]+'.md)'
        assert (root/'dist'/dest.relative_to(root)).exists(),path
        return ']('+prefix+'classroom/'+dest.relative_to(root).as_posix()+')'
    text=re.sub(r'\]\(([^)]+)\)',ref,file.read_text())
    lang=ident[:2]
    if not ident.endswith('-welcome'):
        other=file.with_name('README.zh-CN.md' if lang=='en' else 'README.md')
        if other in files and files[other][0]+'.md' not in text:
            text=text.replace('\n\n','\n\n['+('中文' if lang=='en' else 'English')+']('+files[other][0]+'.md)\n\n',1)
    if ident.endswith('-welcome'):
        text=text.replace('\n\n','\n\n'+('[生成器](%sclassroom/factory-zh.html) · [搜索](%sclassroom/zh.html)' if lang=='zh' else '[URL builder](%sclassroom/factory-en.html) · [Search](%sclassroom/index.html)')%(prefix,prefix)+'\n\n',1)
    if file.parent==labs[2]:
        text=text.replace('\n\n','\n\n['+('生成启动链接' if lang=='zh' else 'Build a Factory URL')+']('+prefix+'classroom/factory-'+lang+'.html)\n\n',1)
    if file.parent in labs:
        text+='\n\n['+('下载练习文件' if lang=='zh' else 'All exercise files')+']('+prefix+'classroom/exercise-files.zip)\n'
    (site/'lessons'/(ident+'.md')).write_text('---\nid: '+ident+'\nslug: '+slug+'\n---\n\n'+text)
(site/'sidebars.js').write_text('module.exports = '+json.dumps(sidebar,ensure_ascii=False,indent=2)+';\n')
print(len(files),'Docusaurus pages')
