"""Build one portable static tree. Serve from a project path or open offline."""
from pathlib import Path
import json,re,os,shutil,html,hashlib,tempfile,zipfile
from markdown_it import MarkdownIt
from course import steps
from html.parser import HTMLParser
root=Path(__file__).resolve().parents[1]
os.chdir(root)
md=MarkdownIt('commonmark',{'html':False}).enable('table')
labs=sorted(root.glob('lab-??-*'))
meta=[json.loads((p/'lab.yaml').read_text()) for p in labs]
assert [r['id'] for r in meta]==[f'{n:02}' for n in range(10)]
esc=html.escape
import argparse
cli=argparse.ArgumentParser()
cli.add_argument('--classroom-domain',help='Private dedicated lab domain. Never publish this build.')
domain=cli.parse_args().classroom_domain
if domain and not re.fullmatch(r'(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}',domain):cli.error('Use the dedicated private DNS suffix only')
Path('.workshop').mkdir(exist_ok=True)
out=Path(tempfile.mkdtemp(prefix='site-',dir=root/'.workshop'))
def put(file,text):
    target=out/file
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(text)
def allowed(f):
    return f.is_file() and not f.is_symlink() and not {'target','__pycache__','.git','.workshop','node_modules','dist'}.intersection(f.parts) and f.suffix in {'.md','.mjs','.inc','.xml','.csv','.js','.json','.ipynb','.sh','.py','.svg','.yaml','.in','.java','.tsv','.txt'} or (f.name=='Containerfile' and f.is_file() and not f.is_symlink())
files=[f for d in labs+[root/'environment',root/'shared',root/'instructor',root/'integrations'] for f in d.rglob('*') if allowed(f)]
files.extend([root/'README.md',root/'README.zh-CN.md',root/'Makefile',root/'environment/workshop.env.example'])
for f in files:
    dest=out/f.relative_to(root)
    dest.parent.mkdir(exist_ok=True,parents=True)
    shutil.copyfile(f,dest)
for name in ['zoom.js','site.js','site.css','factory.js','factory-view.js']:shutil.copy('website/static/'+name,out/name)
for p in Path('website/static/factory').iterdir():
    if p.name.startswith('pinned-') and p.suffix=='.yaml':put('factory/'+p.name,p.read_text())
if (root/'visuals').exists():shutil.copytree(root/'visuals',out/'visuals')
with zipfile.ZipFile(out/'exercise-files.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in files:
        z.write(f,f.relative_to(root))
    for f in (root/'visuals').rglob('*'):
        if f.is_file() and f.suffix in ('.jpg','.png'):z.write(f,f.relative_to(root))
    z.writestr('START-HERE.txt','README.md / README.zh-CN.md\nAll lab guides and images. Download the source release for test and build scripts.\n')
def a(href,name,style=''):return f'<a href="{esc(href)}" class="{style}">{esc(name)}</a>'
def route(p,l):
    n=p.relative_to(root)
    if n.name in ('README.md','README.zh-CN.md'):
        return ('index.html' if l==0 else 'zh.html') if len(n.parts)==1 else '-'.join(n.parts[:-1])+('-en.html' if l==0 else '-zh.html')
    return str(n)
pages={}
for f in files:
    if f.name in ('README.md','README.zh-CN.md'):pages[f.resolve()]=route(f,int(f.name!='README.md'))
def render(f,l):
    def rebase(m):
        rel=m[1]
        if rel.startswith(('https://','http://','#')):return m.group()
        p=(f.parent/rel).resolve()
        if not p.is_relative_to(root) or not p.exists():raise ValueError((f,rel))
        return ']('+pages.get(p,str(p.relative_to(root)))+')'
    s=re.sub(r'\]\(([^)]+)\)',rebase,f.read_text())
    htmltext=md.render(s)
    action='复制命令' if l else 'Copy command'
    tools='<div class="row command-tools"><button class="copy">'+action+'</button><small role="status"></small></div>'
    htmltext=htmltext.replace('<pre><code class="language-bash">',tools+'<pre class="command"><code class="language-bash">')
    return htmltext.replace('<pre><code class="language-text">','<pre class="example-output"><code class="language-text">')
def title(f):return f.read_text().splitlines()[0].lstrip('# ').strip()
def shell(fn,lang,subject,body,active=None,other=None):
    zh=lang==1
    t=lambda z,e:z if zh else e
    home=t('zh.html','index.html')
    factory=t('factory-zh.html','factory-en.html')
    nav=''
    for j,p in enumerate(labs):
        label=meta[j]['id']+'　'+meta[j]['title'][lang]
        if active!=j:nav+=a(route(p/'README.md',lang),label)
        else:
            links=[a(route(p/'README.md',lang),t('本章概览','Overview'))]+[a(route(q,lang),title(q)) for q in steps(p,t('README.zh-CN.md','README.md'))]+[a(route(p/'final-state/README.md',lang),t('最终状态','Final state'))]
            nav+='<details open class="current"><summary>'+esc(label)+'</summary><div class="steps">'+''.join(links)+'</div></details>'
    if other:language=a(other,t('English','中文'))
    else:language=a(home,t('首页','Home'))
    prev=a(home,t('实操首页','Workshop'))
    text=f'''<!doctype html><html lang="{t('zh','en')}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="referrer" content="no-referrer"><title>{esc(subject)} · Dev Spaces</title><link rel="stylesheet" href="site.css"></head>
<body><header><strong>{prev} / Dev Spaces</strong><div>{a(factory,t('启动链接生成器','Factory URL builder'))}{a(t('instructor-zh.html','instructor-en.html'),t('讲师指南','Instructor guide'))}{language}</div></header>
<div class="layout"><aside><label>{t('搜索课程','Search lessons')}<input type="search" id="search" autocomplete="off"></label><div id="hits"></div><span>WORKSHOP　/　3.32.1</span>{nav}</aside><main><small>{t('私网单节点 · 按步骤核对结果','Private single node · Check each result')}</small>{body}</main><nav id="toc"></nav></div>
<dialog><button>{t('关闭','Close')}</button><img alt=""></dialog><script src="search-{t('zh','en')}.js"></script><script src="site.js"></script></body></html>'''
    put(fn,text)
for l in [0,1]:
    zh=l==1
    t=lambda z,e:z if zh else e
    f=t('README.zh-CN.md','README.md')
    search=[]
    for p,href in pages.items():
        if p.name!=f:continue
        group=next((i for i,x in enumerate(labs) if x in p.parents or p in steps(x,f)),None)
        other=pages.get(p.with_name(t('README.md','README.zh-CN.md')))
        body='<article class="block">'+render(p,l)+'</article>'
        if group is not None:
            lab=labs[group]
            body+='<div class="row">'+a('exercise-files.zip',t('全部练习文件','All exercise files'), 'btn')+a(str(p.relative_to(root)),'Markdown')+a('https://github.com/wangzheng422/devspaces-workshop-samples','GitHub')+'</div>'
            seq=[q for x in labs for q in [x/f,*steps(x,f),x/'final-state'/f]]
            n=seq.index(p)
            body+='<div class="row next">'+(a(pages[seq[n-1]],'← '+title(seq[n-1])) if n else '')+(a(pages[seq[n+1]],title(seq[n+1])+' →','btn') if n+1<len(seq) else '')+'</div>'
        elif p.parent==root:
            body='<h1>'+t('从 Git 链接到一分钱的修复','From a Git link to a one-cent fix')+'</h1><p>'+t('观看演示，或把同一套练习带回自己的平台。','Follow the live demo or reproduce it on your own platform.')+'</p><div class="row">'+a(pages[labs[1]/f],t('开发者入口','Developer path'),'btn')+a(pages[labs[0]/f],t('平台准备','Platform setup'),'btn')+a(t('factory-zh.html','factory-en.html'),'Factory URL')+'</div><div class="grid">'+''.join('<a class="tile" href="'+pages[q/f]+'"><small>LAB '+meta[i]['id']+'</small><h2>'+esc(meta[i]['title'][l])+'</h2><p>'+esc((q/f).read_text().split('\n\n')[3])+'</p></a>' for i,q in enumerate(labs))+'</div><details><summary>'+t('查看完整说明','Full guide')+'</summary>'+body+'</details>'
        search.append([href,title(p),p.read_text()])
        shell(href,l,title(p),body,group,other)
    put('search-'+t('zh','en')+'.js','const materials='+json.dumps(search,ensure_ascii=False))
    saved=dict(x.split('\t') for x in (labs[2]/'examples/factory-urls.tsv').read_text().splitlines())
    form=Path('website/static/form-'+t('zh','en')+'.html').read_text()
    if domain:
        form=('<p class="warn">'+t('仅供专用课堂 · ','Private classroom only · ')+domain+'</p>')+form
    allowed_hosts=[] if not domain else [x+'.apps.ws.'+domain for x in ['devspaces','order-git']]
    body='<script>const classroomHosts='+json.dumps(allowed_hosts)+'</script>'+form+'<script>const saved='+json.dumps(saved)+'; const results='+Path('website/static/outcomes.json').read_text()+'</script><script src="factory.js"></script><script src="factory-view.js"></script>'
    shell(t('factory-zh.html','factory-en.html'),l,'Factory URL',body,2,t('factory-en.html','factory-zh.html'))
class Validate(HTMLParser):
    def handle_starttag(self,tag,attrs):
        for k,val in attrs:
            if k in ('src','href') and val and not val.startswith(('https://','#')):
                assert (out/val.split('#')[0]).exists(),(file,val)
for file in out.glob('*.html'):Validate().feed(file.read_text())
if Path('dist').exists():
    assert (Path('dist')/'.built').exists()
    Path('dist').rename(out.with_name('prior-'+out.name))
put('.built','private' if domain else 'public')
out.rename('dist')
print(len(pages),'pages + 2 builders, local links OK')
