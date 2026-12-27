"""Compile the reviewed implementation and run real local HTTP integration tests."""
import json,pathlib,subprocess,sys,tempfile,urllib.request,urllib.error
base=pathlib.Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as classes:
    subprocess.run(['java','-m','jdk.compiler/com.sun.tools.javac.Main','-d',classes,sys.argv[1],base/'SettlementService.java'],check=True)
    p=subprocess.Popen(['java','-cp',classes,'SettlementService',base.parent/'lab-06-python-notebook/orders.csv','0'],stdout=subprocess.PIPE,text=True)
    try:
        port=int(p.stdout.readline().split()[-1])
        http=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        for name,method,expected,status in [('DS-07','GET',130.01,200),('DS-07-R','GET',-130.01,200),('DS-08','GET',None,404),('DS-07','POST',None,405)]:
            try:resp=http.open(urllib.request.Request('http://127.0.0.1:%d/orders/%s'%(port,name),method=method),timeout=5)
            except urllib.error.HTTPError as e:resp=e
            with resp:
                body=json.load(resp)
                print(method,name,resp.code,body,flush=True)
                assert resp.code==status and body.get('posted')==expected
    finally:
        p.terminate()
        p.wait(timeout=10)
