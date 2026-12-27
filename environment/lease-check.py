"""Accept the dedicated classroom only after fresh post-restore leader renewals."""
import datetime,json,subprocess,time
names=[('openshift-kube-scheduler','kube-scheduler'),('openshift-kube-controller-manager','cluster-policy-controller-lock')]
started=time.time()
while True:
    ready=True
    for ns,name in names:
        item=json.loads(subprocess.check_output(['oc','-n',ns,'get','lease',name,'-o','json'],timeout=20))
        t=datetime.datetime.fromisoformat(item['spec']['renewTime'].replace('Z','+00:00')).timestamp()
        age=time.time()-t
        ready=ready and t>started and 0<=age<item['spec']['leaseDurationSeconds']
        print(name,item['spec']['renewTime'],round(age),flush=True)
    if ready:break
    if time.time()-started>480:raise SystemExit('Controller renewals pending')
    time.sleep(10)
