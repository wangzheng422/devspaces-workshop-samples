"""Bounded load on synthetic DS-07 workspaces. No mutation of developer source trees."""
import argparse,concurrent.futures,json,math,re,statistics,subprocess,time,sys
from pathlib import Path
def oc(*args,timeout=100):
    r=subprocess.run(['oc',*args],capture_output=True,text=True,timeout=timeout)
    if r.returncode:raise RuntimeError(r.stderr[:190])
    return r.stdout.strip()
def inventory():
    objects=json.loads(oc('get','pods','-A','-l','controller.devfile.io/devworkspace_id','-o','json'))['items']
    live={}
    for p in objects:
        m=p['metadata']
        ns=m['namespace']
        if not re.fullmatch(r'lab\d\d-devspaces',ns) or m.get('deletionTimestamp'):continue
        if not any(c['type']=='Ready' and c['status']=='True' for c in p['status'].get('conditions',[])):continue
        if ns in live:raise RuntimeError('two ready workspaces in '+ns)
        live[ns]=p
    return live
def selected(i,p):
    c=next(x for x in p['spec']['containers'] if x['name']=='tools')
    if c['image']!=ledger['image']:raise ValueError('Unexpected workspace image')
    r=c['resources']
    return {'user':i,'pod':p['metadata']['name'],'image':c['image'].split('@')[-1],
            'cpu':r['requests']['cpu'],'limit':r['limits']['cpu'],'mem':r['requests']['memory']}
def sample(v):
    stamp=time.time()
    try:
        reply=oc('-n','lab%02d-devspaces'%v['user'],'exec',v['pod'],'-c','tools','--','bash','-ec',r'''
src=/projects/a
test "$(git -C "$src" rev-parse HEAD)" = "$1"
tmp=$(mktemp -d)
trap 'rm -f "$tmp/Order.java" "$tmp/Preview.java" "$tmp/test.sh" "$tmp/OrderTest.java" "$tmp/lines"; rmdir "$tmp"' EXIT
git -C "$src" archive "$1" Order.java Preview.java test.sh OrderTest.java | tar xf - -C "$tmp"
cd "$tmp"
sed -i 's/RoundingMode.DOWN/RoundingMode.HALF_UP/' Order.java
start=$(date +%s%N)
cpu=$(awk '/^usage_usec /{print $2}' /sys/fs/cgroup/cpu.stat)
throttle=$(awk '/^throttled_usec /{print $2}' /sys/fs/cgroup/cpu.stat)
export JAVA_TOOL_OPTIONS=-Dfile.encoding=UTF-8
bash test.sh > lines
elapsed=$(($(date +%s%N)-start))
used=$(($(awk '/^usage_usec /{print $2}' /sys/fs/cgroup/cpu.stat)-cpu))
waited=$(($(awk '/^throttled_usec /{print $2}' /sys/fs/cgroup/cpu.stat)-throttle))
echo "$start $elapsed $used $waited $(cat /sys/fs/cgroup/memory.current) $(grep -c '^PASS' lines) $(git -C "$src" rev-parse HEAD)"
''','bash',revision)
        begin,elapsed,used,throttled,memory,passes,rev=reply.splitlines()[-1].split()
        assert int(passes)==5 and rev==revision
        v.update(status='pass',begin=int(begin)/1e9,build_seconds=int(elapsed)/1e9,cpu_seconds=int(used)/1e6,throttled_seconds=int(throttled)/1e6,memory_mib=round(int(memory)/1048576,1),revision=rev)
    except Exception as e:
        v.update(status=type(e).__name__,reason=str(e)[:170])
    v['request_seconds']=round(time.time()-stamp,3)
    return v

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('output',type=Path)
    cli.add_argument('users',type=int,nargs='+')
    cli.add_argument('--repeats',type=int,default=1,choices=[1])
    cli.add_argument('--pause',type=float,default=5)
    a=cli.parse_args()
    if len(set(a.users))!=len(a.users) or len(a.users) not in (1,10) or min(a.users)<1 or max(a.users)>99:cli.error('Select 1 or 10 distinct lab account numbers (1–99).')
    ledger=json.loads(Path('.workshop/resources.json').read_text())
    revision=ledger['gitA']
    if oc('get','clusterversion','version','-o','jsonpath={.metadata.uid}')!=ledger['cluster']:sys.exit('Wrong cluster')
    a.output.mkdir(parents=True,exist_ok=False)
    for roundno in range(1,a.repeats+1):
        live=inventory()
        selected_pods=[selected(i,live['lab%02d-devspaces'%i]) for i in a.users]
        with concurrent.futures.ThreadPoolExecutor(len(selected_pods)) as pool:
            vals=list(pool.map(sample,selected_pods))
        passing=[v for v in vals if v['status']=='pass']
        durations=sorted(v['build_seconds'] for v in passing)
        peak=max([sum(r['begin']<=v['begin']<r['begin']+r['build_seconds'] for r in passing) for v in passing] or [0])
        result=dict(round=roundno,ready=len(live),requested=len(vals),overlap=peak,passed=len(durations),profiles=sorted(set(x['cpu'] for x in vals)))
        if durations:result.update(p50=round(statistics.median(durations),3),p95=round(durations[math.ceil(.95*len(durations))-1],3))
        (a.output/f'{roundno:02}.json').write_text(json.dumps(dict(summary=result,samples=vals),indent=2)+'\n')
        print(json.dumps(result),flush=True)
        if len(vals)!=len(durations):
            print(next(v for v in vals if v['status']!='pass'))
            sys.exit(1)
        if roundno!=a.repeats: time.sleep(a.pause)
