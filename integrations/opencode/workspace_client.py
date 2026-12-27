"""Run in the tools container. Send only the assigned exercise to the local provider adapter."""
from pathlib import Path
import hashlib,json,os,subprocess,sys,shutil
os.umask(0o077)
mode=sys.argv[1]
assert mode in ('guided','repair','refusal')
here=Path.cwd()
assert here.name=='a'
assert subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()=='1f37b4e2e95980030258f0efece203661875155f'
dest=Path('/tmp/ds07-'+mode)
dest.mkdir()
repo=dest/'order'
repo.mkdir()
home=dest/'home'
home.mkdir()
for name in ('Order.java','OrderTest.java','Preview.java','test.sh'):
    raw=subprocess.check_output(['git','show','HEAD:'+name])
    assert (here/name).read_bytes()==raw
    (repo/name).write_bytes(raw)
cfg={'enabled_providers':['workshop'],'provider':{'workshop':{'npm':'@ai-sdk/openai-compatible','name':'AIHubMix','options':{'baseURL':'http://127.0.0.1:18321/v1','apiKey':'local-only'},'models':{'gpt-6-luna':{'name':'gpt-6-luna','tool_call':True}}}},'permission':{'*':'deny','read':{'*':'deny','Order.java':'allow','OrderTest.java':'allow'},'edit':{'*':'deny','Order.java':'ask' if mode=='refusal' else 'allow'}},'share':'disabled','autoupdate':False}
if mode=='guided':
    cfg['instructions']=['/.agent/AGENTS.md']
    print('Instruction SHA-256',hashlib.sha256(Path('/.agent/AGENTS.md').read_bytes()).hexdigest(),flush=True)
(home/'opencode.json').write_text(json.dumps(cfg,indent=2))
env={'PATH':os.environ['PATH'],'HOME':str(home),'OPENCODE_CONFIG':str(home/'opencode.json'),'OPENCODE_DISABLE_AUTOUPDATE':'1','OPENCODE_DISABLE_DEFAULT_PLUGINS':'1','OPENCODE_DISABLE_MODELS_FETCH':'1','OPENCODE_DISABLE_CLAUDE_CODE':'1','LANG':'C.UTF-8'}
cmd=['/tmp/ds07-bin/opencode','run','--format','json','-m','workshop/gpt-6-luna','Read just the two named files Order.java and OrderTest.java using two read calls. Do not list or read directories. The sale and refund totals fail. Use one minimal patch to fix only the rounding rule in Order.java. Keep tests intact. Do not execute commands. If permission is refused stop. Explain briefly.']
(dest/'command.json').write_text(json.dumps(cmd))
print('OpenCode / AIHubMix / gpt-6-luna /',mode,flush=True)
with (dest/'client.jsonl').open('w') as out:
    p=subprocess.Popen(cmd,cwd=repo,env=env,stdout=subprocess.PIPE,text=True)
    for line in p.stdout:
        out.write(line)
        part=json.loads(line).get('part',{})
        if 'tool' in part:print(part['tool'],part['id'],part['state']['status'],flush=True)
        if part.get('text'):print(part['text'],flush=True)
    assert p.wait()==0
for f in ('OrderTest.java','test.sh','Preview.java'):
    assert (here/f).read_bytes()==(repo/f).read_bytes()
candidate=repo/'Order.java'
print('Order.java SHA-256',hashlib.sha256(candidate.read_bytes()).hexdigest())
status=subprocess.run(['diff','-u','Order.java',candidate]).returncode
assert status==(0 if mode=='refusal' else 1)
