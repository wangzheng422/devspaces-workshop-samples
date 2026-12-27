"""Identify inconsistent pins before an isolated cluster rehearsal."""
from pathlib import Path
import json
pins=json.loads(Path('environment/versions.json').read_text())
for path in ['environment/workshop.py','integrations/context.sh','tests/s0.py']:
 assert pins['ocp'] in Path(path).read_text(),path
for name,paths in {'opencode':['integrations/opencode/fetch.sh','integrations/opencode/README.md'],'openshell':['integrations/openshell/fetch.sh','integrations/openshell/controls.sh'],'helm':['integrations/openshell/fetch.sh'],'nbclient':['lab-06-python-notebook/execute.sh'],'ipykernel':['lab-06-python-notebook/execute.sh']}.items():
 for path in paths:assert pins[name] in Path(path).read_text(),path
for item in ['react','react-dom','@docusaurus/core','@mdx-js/react']:
 for file in ['package.json','package-lock.json']:
    data=json.loads((Path('website')/file).read_text())
    assert (data['dependencies'][item] if file=='package.json' else data['packages']['node_modules/'+item]['version'])==pins[item]
print('PASS version consistency')
