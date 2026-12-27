from playwright.sync_api import sync_playwright
from pathlib import Path
import os
path=Path('website/build').resolve()
prefix='/'+os.environ.get('GITHUB_REPOSITORY','wangzheng422/devspaces-workshop-samples').split('/')[1]+'/'
host='https://local.invalid'
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    page=browser.new_page(viewport={'width':1440,'height':960},service_workers='block')
    errors=[]
    def route(r):
        if not r.request.url.startswith(host+prefix):errors.append('external');r.abort();return
        f=path/r.request.url.split('?',1)[0][len(host+prefix):]
        if f.is_dir():f=f/'index.html'
        if not f.is_file():errors.append(f.name);r.abort();return
        r.fulfill(path=f)
    page.route('**/*',route)
    page.on('pageerror',lambda e:errors.append(str(e)))
    for slug in ('','zh/','en/lab-02-factory-url/','zh/lab-05-storage-lifecycle/','classroom/factory-zh.html'):
        page.goto(host+prefix+slug,wait_until='networkidle')
        assert page.locator('h1').count()>=1
        if 'lab-' in slug:
            assert page.locator('article img').first.evaluate('i=>i.naturalWidth>0')
            assert page.locator('aside').is_visible()
        page.screenshot(path='../previews/pages-'+(slug.strip('/').replace('/','-') or 'home')+'.png')
        print(slug,page.title()[:62])
    assert not errors,errors[:6]
    browser.close()
