"""Aggregate measured container usage, never replacing missing metrics with zero."""
import json,sys,statistics,math,csv
from pathlib import Path
def amount(x,kind):
    if x is None:return None
    scale={'n':1e-9,'u':1e-6,'m':.001,'Ki':1024,'Mi':1024**2,'Gi':1024**3,'Ti':1024**4,'k':1000,'M':1e6,'G':1e9}
    for key,mult in scale.items():
        if str(x).endswith(key):return float(x[:-len(key)])*mult/(1024**3 if kind=='memory' else 1)
    return float(x)/(1024**3 if kind=='memory' else 1)
def stats(samples):
    v=sorted(x for x in samples if x!=None)
    if not v:return ['n/a']*3
    return [round(x,4) for x in [statistics.median(v),v[math.ceil(.95*len(v))-1],max(v)]]
out=csv.writer(sys.stdout)
out.writerow(['phase','active','group','samples','max_containers','missing_cpu','request_cpu','request_gib','cpu50','cpu95','cpu_peak','gib50','gib95','gib_peak'])
for phase in sorted(Path(sys.argv[1]).iterdir()):
    if not phase.is_dir() or not (phase/"0000.json").exists():continue
    records=[json.loads(f.read_text()) for f in sorted(phase.glob('*.json')) if f.stem.isnumeric()]
    if not records:continue
    active=sorted({r['active'] for r in records})
    for group in ['platform','workspace','tasks','services','ocp']:
        counts=[]
        measured=[]
        requested=[]
        for r in records:
            rows=[x for x in r['containers'] if x['group']==group]
            counts.append(len(rows))
            def total(kind,source):
                vals=[amount((x['usage'] or {}).get(kind) if source=='usage' else x['resources'].get('requests',{}).get(kind,'0'),kind) for x in rows]
                return None if None in vals else sum(vals)
            measured.append((total('cpu','usage'),total('memory','usage')))
            requested.append((total('cpu','requests'),total('memory','requests')))
        out.writerow([phase.name,'/'.join(map(str,active)),group,len(records),max(counts),sum(v[0]==None for v in measured),
          *[round(statistics.median(x),4) for x in zip(*requested)],*stats([x[0] for x in measured]),*stats([x[1] for x in measured])])
