"""Interactive client, fixed task. The reviewer must choose the response to the permission prompt."""
from pathlib import Path
import json,os,subprocess,sys
os.umask(0o077)
assert Path.cwd()==Path('/projects/a')
dest=Path('/tmp/ds07-review2')
dest.mkdir()
repo=dest/'order'
repo.mkdir()
home=dest/'home'
home.mkdir()
for name in ('Order.java','OrderTest.java','Preview.java','test.sh'):
    (repo/name).write_bytes(subprocess.check_output(['git','show','HEAD:'+name]))
cfg=json.loads(Path('/tmp/ds07-guided/home/opencode.json').read_text())
cfg['permission']['edit']['Order.java']='ask'
cfg['model']='workshop/gpt-6-luna'
(home/'opencode.json').write_text(json.dumps(cfg,indent=2))
env={k:os.environ[k] for k in ['TERM','PATH','COLORTERM','LANG'] if k in os.environ}
env.update(HOME=str(home),OPENCODE_CONFIG=str(home/'opencode.json'),OPENCODE_DISABLE_AUTOUPDATE='1',OPENCODE_DISABLE_DEFAULT_PLUGINS='1',OPENCODE_DISABLE_MODELS_FETCH='1',OPENCODE_DISABLE_CLAUDE_CODE='1')
os.chdir(repo)
os.execve('/tmp/ds07-bin/opencode',['opencode','--standalone'],env)
