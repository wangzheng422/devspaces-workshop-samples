"""Exercise the private DNS opt-in without issuing a network request."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import subprocess,sys
domain=sys.argv[1] if sys.argv[1:] else 'preview-only.test'
assert Path('dist/.built').read_text()=='private'
r=subprocess.run([sys.executable,'website/pages.py'],capture_output=True)
assert r.returncode and b'Private classroom cannot be deployed' in r.stderr
with sync_playwright() as pw:
    b=pw.chromium.launch()
    page=b.new_page(offline=True)
    for lang in ['en','zh']:
        page.goto(Path('dist/factory-'+lang+'.html').resolve().as_uri())
        for name in ['python','python-new','nodejs']:
            page.select_option('#preset',name)
            root='https://devspaces.apps.ws.'+domain
            git='https://order-git.apps.ws.'+domain+'/stacks.git'
            page.fill('#host',root)
            page.fill('#source',git)
            path=('nodejs' if name=='nodejs' else 'python')+'.yaml'
            page.fill('#path',path)
            assert page.locator('#launch').get_attribute('href')==root+'/#'+git+'?devfilePath='+path+'&storageType=ephemeral'+('&new' if name=='python-new' else '')
            page.fill('#source',git.replace(domain,'retired.test'))
            assert not page.locator('#launch').get_attribute('href')
            page.fill('#source',git)
            page.fill('#host',root.replace(domain,'retired.test'))
            assert not page.locator('#launch').get_attribute('href')
        print(lang,'private pair accepted, other .test hosts and publishing rejected')
    b.close()
