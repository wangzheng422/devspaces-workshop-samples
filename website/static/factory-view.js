(()=>{
 const $=id=>document.getElementById(id)
 const zh=document.documentElement.lang==='zh'
 const tr=(a,b)=>zh?a:b
 const tests={
  'python':['echo "$WORKSHOP_STACK"','python3 hello.py','Workshop Python: 42'],
  'python-new':['git rev-parse HEAD','python3 hello.py','Workshop Python: 42'],
  'nodejs':['echo "$WORKSHOP_STACK"','node hello.js','Workshop Node.js: 42'],
  remotes:['git remote -v','origin  /  upstream  /  workshop-ref'],
  'raw-editor':['Ops Cockpit'],
  opencode:['opencode --version'],
  default:['oc get pvc','oc get dw -o yaml'],
  temporary:['oc get dw -o yaml','controller.devfile.io/storage-type: ephemeral'],
  resources:['oc get pod -o yaml','spec.containers[].resources.limits'],
  'resources-base':['oc get pod -o yaml','status.containerStatuses[].imageID']
 }
 const pairs={'python':'python-new','python-new':'python',nodejs:'python',remotes:'python-new',opencode:'resources',default:'temporary',temporary:'default',resources:'resources-base','resources-base':'resources','raw-editor':'temporary'}
 const section=document.createElement('section')
 section.id='comparison'
 $('url').closest('.grid').after(section)
 function add(tag,value,cls=''){
  const el=document.createElement(tag)
  el.textContent=value;el.className=cls;section.append(el);return el
 }
 function update(){
  section.replaceChildren()
  const preset=$('preset').value
  const variant='3.32.1'
  const href=$('url').textContent
  if(!preset||!href){
    add('p',tr('自定义地址请在目标环境核对对象，没有实测结论。','Verify the resulting object for a custom link. No recorded result applies.'))
    return
  }
  const pair=pairs[preset]
  const other=href.split('/#')[0]+'/#'+saved[pair].split('/#')[1]
  add('small',tr('只比较本次改变的参数','Compare changed options'))
  add('h2',preset+'  ↔  '+pair)
  for(const [label,url,ref] of [[preset,href,other],[pair,other,href]]){
    add('strong',label)
    const pre=add('pre','')
    const [base,params='']=url.split('?')
    const old=new Set((ref.split('?')[1]||'').split('&'))
    pre.append(document.createTextNode(base))
    params.split('&').filter(Boolean).forEach((arg,index)=>{
       pre.append(document.createTextNode(index?'&':'?'))
       const span=document.createElement(old.has(arg)?'span':'mark')
       span.textContent=arg;pre.append(span)
    })
  }
  const switcher=add('button',tr('改用对照预设','Load comparison preset')+' · '+pair)
  switcher.onclick=()=>{$('preset').value=pair;$('preset').dispatchEvent(new Event('change'));$('url').scrollIntoView({block:'center'})}
  const record=results[preset]
  add('h3',variant+' · '+tr('验证状态','Verification'))
  add('p',record?record[zh?'zh':'en']:tr('参数示例。请核对当前服务是否支持，再检查生成的工作区对象。','Example only. Verify support on your service and inspect the resulting workspace.'),record?'ok':'warn')
  add('h3',tr('核对命令或期望值','Checks or expected values'))
  add('pre',tests[preset].join('\n'))
  const link={'python':'python','python-new':'python',remotes:'python',nodejs:'nodejs',resources:'base','resources-base':'base',opencode:'base',temporary:'base',default:'base'}[preset]
  if(link)add('a',tr('查看固定提交的 Devfile','Inspect the pinned Devfile')).href='factory/pinned-'+link+'-devfile.yaml'
 }
 for(const id of ['preset','new','path','source','host','storage','kind','reset']){
  for(const type of ['change','input','click'])$(id).addEventListener(type,()=>queueMicrotask(update))
 }
 update()
})()
