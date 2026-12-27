"""Run on Rocky only. Forward a bounded set of synthetic requests, never provider credentials."""
from provider import MODEL,connect
from pathlib import Path
import signal,base64,sys,subprocess,json,time,urllib.error,os
os.umask(0o077)
folder=Path(sys.argv[1])
folder.mkdir(exist_ok=False,parents=True)
with (folder/'trace.jsonl').open('x') as log:
    def record(**data):
        print(json.dumps(dict(at=time.time(),**data)),file=log,flush=True)
        print(data,flush=True)
    p=subprocess.Popen(sys.argv[2:],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    def finish(*args):
        p.terminate()
        p.wait()
        sys.exit()
    signal.signal(signal.SIGTERM,finish)
    assert p.stdout.readline().strip()==b'adapter ready'
    record(ready=True)
    for i in range(10):
        msg=p.stdout.readline()
        if not msg:break
        body=base64.b64decode(msg.strip(),validate=True)
        payload=json.loads(body)
        assert len(body)<240000 and payload.get('model')==MODEL and payload['stream']
        replies=[m['tool_call_id'] for m in payload['messages'] if m.get('role')=='tool']
        record(route='/v1/chat/completions',model=MODEL,replies=replies)
        try:
            with connect('chat/completions',body) as r:
                record(status=r.status)
                p.stdin.write(b'200\n')
                for line in r:
                    if line.startswith(b'data: {'):
                        packet=json.loads(line[6:])
                        for item in packet.get('choices',[]):
                            for tool in item.get('delta',{}).get('tool_calls',[]):
                                if tool.get('id'):record(call=tool['id'],name=tool['function']['name'])
                        if packet.get('usage'):record(tokens=packet['usage']['total_tokens'])
                    p.stdin.write(base64.b64encode(line)+b'\n')
                    p.stdin.flush()
                p.stdin.write(b'\n')
        except urllib.error.HTTPError as e:
            record(error=e.code)
            p.stdin.write(str(e.code).encode()+b'\n')
        p.stdin.flush()
    p.stdin.close()
    sys.exit(p.wait(timeout=15))
