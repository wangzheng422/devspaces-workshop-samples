from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,re
root=Path(sys.argv[1] if sys.argv[1:] else 'dist').resolve()
shots=Path(sys.argv[2] if len(sys.argv)>2 else '.workshop/previews')
shots.mkdir(exist_ok=True,parents=True)
with sync_playwright() as pw:
 b=pw.chromium.launch()
 p=b.new_page(offline=True,viewport={'width':1440,'height':900})
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.on('request',lambda r:errors.append(r.url) if r.url.startswith(('http:','https:')) else None)
 pages=sorted(root.glob('*.html'))
 for width in [1440,390]:
    p.set_viewport_size({'width':width,'height':900})
    for f in pages:
        p.goto(f.as_uri())
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(f,width)
        assert all(p.locator('img[src]').evaluate_all('els=>els.map(i=>i.naturalWidth>0)')),(f,width)
        if f.name.startswith('lab-'):
            nav=p.locator('aside .current')
            assert nav.count()==1 and nav.locator('a[aria-current=page]').count()==1,f
            assert nav.evaluate('n=>n.open && (!n.nextElementSibling || n.nextElementSibling.offsetTop>=n.offsetTop+n.offsetHeight-1)'),f
        if f.name in ('index.html','zh.html','factory-en.html','factory-zh.html','lab-05-storage-lifecycle-zh.html'):
            p.screenshot(path=shots/(str(width)+'-'+f.stem+'.png'))
        assert not errors,errors
    print(width,len(pages),'pages offline, link navigation and fit OK',flush=True)
 p.set_viewport_size({'width':1440,'height':900})
 for lang in ('en','zh'):
    p.goto((root/('factory-'+lang+'.html')).as_uri())
    expected=dict(r.split('\t') for r in (root/'lab-02-factory-url/examples/factory-urls.tsv').read_text().splitlines())
    for key,url in expected.items():
        p.select_option('#preset',key)
        assert p.locator('#url').inner_text()==url,key
        assert not p.locator('#launch').get_attribute('href')
    p.fill('#host','https://platform.internal')
    p.select_option('#preset','remotes')
    assert not p.locator('#launch').get_attribute('href')
    p.select_option('#preset','python')
    p.click('#reset')
    p.check('#new')
    assert p.locator('#launch').get_attribute('href').endswith('?new')
    p.fill('#path','devfiles/测试 a.yaml')
    assert '%E6%B5%8B%E8%AF%95%20a.yaml&new' in p.locator('#url').inner_text()
    p.click('#copy')
    p.locator('#feedback').wait_for(state='visible',timeout=4000)
    assert p.inner_text('#feedback') in ('已复制','Copied')
    p.select_option('#kind','raw')
    assert not p.inner_text('#url')
    p.fill('#path','');p.fill('#source','https://git.internal/project.yaml')
    assert p.locator('#launch').get_attribute('href')=='https://platform.internal/#https://git.internal/project.yaml?new'
    for s in ['https://' + 'x:y@host/a.yaml','https://host/a.yaml?x=1','https://host/a.yaml#hash','http://host/a.yaml','javascript:alert(0)','']:
        p.fill('#source',s)
        assert not p.inner_text('#url') and not p.locator('#launch').get_attribute('href')
    p.goto((root/('lab-05-storage-lifecycle-'+lang+'.html')).as_uri())
    p.click('aside .current summary');assert not p.locator('.steps').is_visible()
    p.click('aside .current summary');p.locator('.steps a').nth(1).click()
    p.locator('article img').first.click();assert p.locator('dialog').is_visible()
    p.keyboard.press('Escape')
    p.fill('#search','settlement');assert p.locator('#hits a').count()>0
    print(lang,'10 URL presets, copy, negative cases, accordion, image zoom and search passed')
 assert not errors,errors
 b.close()
# Reopen the extracted customer kit without any network access.
with sync_playwright() as pw:
 b=pw.chromium.launch()
 p=b.new_page(offline=True,viewport={'width':1440,'height':900})
 for lang in ['en','zh']:
    for part,n in [('keycloak','00'),('orders','07'),('opencode','08'),('openshell','08')]:
        f=root/('integrations-'+part+'-'+lang+'.html')
        p.goto(f.as_uri())
        assert p.locator('aside .current summary').inner_text().startswith(n)
        assert p.locator('aside .current a[aria-current=page]').count()==1
        assert p.locator('.next a').count()==2
        assert p.locator('header a').last.get_attribute('href')=='integrations-'+part+'-'+('en' if lang=='zh' else 'zh')+'.html'
    p.goto(next(root.glob('lab-03-*-05-default-editor-extensions-'+lang+'.html')).as_uri())
    for cat in ['screens','slides']:
        picture=p.locator('article img[src*="/'+cat+'/"]').first
        picture.click()
        p.locator('dialog[open] img').wait_for(timeout=4000)
        assert p.locator('dialog img').get_attribute('src').endswith(picture.get_attribute('src'))
        p.keyboard.press('Escape')
    assert not p.locator('video,a[href$=".mp4"],a[href$=".webm"]').count()
    print(lang,'integration routes, language switch, slide and screenshot enlargement OK')
 b.close()
