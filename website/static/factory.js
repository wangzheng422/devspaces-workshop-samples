(()=>{
const $=id=>document.getElementById(id),t=(z,e)=>document.documentElement.lang==='zh'?z:e
const preset=$('preset'),host=$('host'),source=$('source'),kind=$('kind'),path=$('path'),storage=$('storage'),force=$('new'),launch=$('launch')
const desc={
 devfilePath:t('在 Git 提交中选择相对路径，检查工具容器的环境变量和运行命令。','Choose a relative file in this revision. Inspect environment and run command.'),
 storageType:t('临时存储。停止前将代码推送到已授权的仓库。','Temporary storage. Push changes to an approved repository before stopping.'),
 new:t('请求新的工作区和 UID。需要可用配额。','Request another workspace UID. Requires available quota.'),
 image:t('Raw 工具镜像，验证运行中的 imageID。','Raw tools image. Verify the running imageID.'),
 memoryLimit:t('请求覆盖内存上限，检查 Pod 最终 limits。','Memory limit override. Check the resulting pod limits.'),
 cpuLimit:t('请求覆盖 CPU 上限，不能用来推算 CPU request。','CPU limit override. Check requests separately.'),
 remotes:t('额外 Git 远端，执行 git remote -v。','Extra Git remotes. Run git remote -v.'),
 'ai-provider':t('需有注册的提供方，注入 CLI 不证明模型调用。','Requires a registered provider. CLI injection alone cannot prove a model call.'),
 'che-editor':t('指定编辑器定义，需允许该来源。','Select an editor definition from an approved origin.')
}
let extras=[],locked=false
function fail(z,e){throw Error(t(z,e))}
function readUrl(el,base){
 const s=el.value.trim()
 if(!s) fail('请填写服务地址和来源。','Enter both the service and source URLs.')
 if(/[?#]/.test(s))fail('请移除已有查询串或片段。请使用干净的固定地址，在下方添加选项。','Remove existing queries or fragments. Use a clean pinned URL and add options below.')
 if(!/^https:\/\//i.test(s))fail('仅接受 https:// 地址。','Use an https:// URL.')
 if(/[\s\\@\x00-\x1f]|%(?![\da-f]{2})|%(?:25|40|23|3f|2f|5c|0a|0d)|\/\.{1,2}(?:\/|$)|%2e|^https:\/\/\//i.test(s)||/^(?:https:\/\/)[^/]*%/i.test(s))fail('地址含凭据、空白、相对段或不安全编码。','Remove credentials, whitespace, traversal or ambiguous encoding.')
 let u
 try{u=new URL(s);decodeURIComponent(s)}catch{fail('无法解析地址。','Invalid URL or encoding.')}
 if(!u.hostname||u.username||u.password||u.hostname.includes('..')||u.hostname.endsWith('.')||/^(?:-|\.)|-$/.test(u.hostname))fail('请检查主机名，禁止凭据。','Check hostname. Embedded credentials are not allowed.')
 if(base&&u.pathname!=='/')fail('服务基地址只填协议、主机和可选端口，去掉 Dashboard 路径。','Use only the service origin including optional port. Remove the dashboard path.')
 if(!base&&u.pathname==='/')fail('来源需要仓库或文件路径。','Provide a repository or file path.')
 return u
}
function update(){
 launch.removeAttribute('href');launch.setAttribute('aria-disabled','true')
 $('copy').disabled=true;$('problem').textContent='';$('before').textContent='';$('url').textContent='';$('effects').replaceChildren();$('feedback').textContent=''
 try{
 const h=readUrl(host,true),s=readUrl(source,false),raw=kind.value==='raw',p=path.value.trim()
 if(raw&&p)fail('Raw 已指定文件，请清空 devfilePath。','Raw already selects a file. Clear devfilePath.')
 if(raw&&!/\.ya?ml$/i.test(s.pathname))fail('本工具的 Raw 模式要求直接指向 .yaml 或 .yml 文件。','This builder expects a direct .yaml or .yml file in Raw mode.')
 if(!raw&&/\.ya?ml$/i.test(s.pathname))fail('YAML 来源请选择 Raw。','Choose Raw for a YAML file.')
 if(p&&(!/\.ya?ml$/i.test(p)||/[\\?#&=%:@\x00-\x1f]/.test(p)||p.split('/').some(v=>!v||v==='.'||v==='..'||v!==v.trim())))fail('Devfile 请填仓库内的相对 YAML 路径，不用预先编码。','Use an unencoded relative YAML path inside the repository.')
 const args=[]
 if(p)args.push('devfilePath='+p.split('/').map(encodeURIComponent).join('/'))
 args.push(...extras)
 if(storage.value)args.push('storageType=ephemeral')
 if(force.checked)args.push('new')
 const bare=h.origin+'/#'+s.href
 $('before').textContent=bare
 $('url').append(document.createTextNode(bare))
 const explain=(key,val)=>{let li=document.createElement('li'),title=document.createElement('strong');title.textContent=key+' · ';li.append(title,document.createTextNode(val));$('effects').append(li)}
 explain(raw?'Raw':'Git',raw?t('直接读取模板文件。','Use the template file directly.'):t('从仓库启动。没有定义时还需核对平台默认组件。','Import a repository. Check default components if it lacks a definition.'))
 if(args.length){
   const m=document.createElement('mark')
   m.textContent='?'+args.join('&');$('url').append(m)
   for(const x of args){let k=x.split('=')[0];explain(k,desc[k])}
 }
 if(!storage.value)explain('storageType ∅',t('使用平台策略，需核实是否持久化。','Use platform policy. Confirm persistence.'))
 if(!force.checked)explain('new ∅',t('允许复用匹配条目，比较 UID。','A matching workspace may be reused. Compare UIDs.'))
 const retired=u=>/(^|\.)(invalid|test|example|example\.(com|net|org))$/i.test(u.hostname)
 $('copy').disabled=false
 if(preset.value==='remotes'){$('problem').textContent=t('多仓库示例仅供比较。请先核对远程仓库权限。','Compare only. Verify access to each remote first.');return}
 if(classroomHosts.length&&(h.host!==classroomHosts[0]||(s.hostname.endsWith('.'+classroomHosts[0].split('.').slice(3).join('.'))&&s.host!==classroomHosts[1]))){$('problem').textContent=t('请核对本次课堂的服务主机和 Git 主机。','Check the designated classroom service and Git host.');return}
 if([h,s].some(u=>u.hostname.split('.').includes('ds8-dbaf44f2'))){$('problem').textContent=t('课堂地址已退役，请换用自己的环境。','Retired classroom address. Use your own host.');return}
 if((retired(h)&&h.hostname!==classroomHosts[0])||(retired(s)&&s.hostname!==classroomHosts[1])){$('problem').textContent=t('示例或退役地址，仅供复制。替换为讲师授权的真实地址后才可打开。','Reserved or retired address. Copy only. Replace with instructor-approved URLs to open.');return}
 launch.href=$('url').textContent;launch.setAttribute('aria-disabled','false')
 }catch(e){$('problem').textContent=e.message}
}
function apply(key){
 const [s,q='']=saved[key].split('#')[1].split('?')
 source.value=s;kind.value=/\.yaml$/.test(s)?'raw':'git'
 const params=new URLSearchParams(q)
 path.value=params.get('devfilePath')||'';storage.value=params.get('storageType')||'';force.checked=params.has('new')
 extras=q.split('&').filter(x=>x&&!/^(?:devfilePath=|storageType=|new$)/.test(x))
 locked=extras.length>0
 for(const el of [kind,path,source,storage,force])el.disabled=locked
 $('locked').hidden=!locked;update()
}
function clear(){
 extras=[];locked=false;preset.value='';path.value='';storage.value='';force.checked=false
 for(const el of [kind,path,source,storage,force])el.disabled=false
 $('locked').hidden=true;update()
}
$('reset').onclick=clear
preset.onchange=()=>preset.value?apply(preset.value):clear()
for(const el of [host,source,kind,path,storage,force])el.oninput=()=>{if(el!==host)preset.value='';update()}
$('copy').onclick=()=>copyText($('url').textContent,$('feedback'))
launch.onclick=e=>{if(!launch.hasAttribute('href'))e.preventDefault()}
window.addEventListener('pagehide',()=>{host.value='';source.value='';clear()})
preset.value='python';apply('python')
})()
