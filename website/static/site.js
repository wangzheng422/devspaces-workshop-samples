async function copyText(value,feedback){
 let ok=false
 try{await navigator.clipboard.writeText(value);ok=true}catch{
 const a=document.createElement('textarea');a.value=value;a.style.position='fixed';a.style.top='0';document.body.append(a);a.select()
 try{ok=document.execCommand('copy')}catch{}a.remove()
 }
 feedback.textContent=document.documentElement.lang==='zh'?(ok?'已复制':'请手动选择并复制'):(ok?'Copied':'Select and copy manually')
}
document.querySelectorAll('.copy').forEach(b=>b.onclick=()=>copyText(b.parentElement.nextElementSibling.textContent,b.nextElementSibling))
const box=document.querySelector('dialog')
if(box){
 document.querySelectorAll('.zoom').forEach(b=>b.onclick=()=>{box.querySelector('img').src=b.querySelector('img').src;box.showModal()})
 box.querySelector('button').onclick=()=>box.close()
 box.onclick=e=>{if(e.target===box)box.close()}
}
for(const link of document.querySelectorAll('aside .steps a')){
 if(link.href.split('#')[0]===location.href.split('#')[0]){
  link.setAttribute('aria-current','page')
  const a=document.querySelector('aside')
  a.scrollTop=Math.max(0,link.getBoundingClientRect().top-a.getBoundingClientRect().top-a.clientHeight*.48)
 }
}
for(const img of document.querySelectorAll('article img'))img.onclick=()=>{box.querySelector('img').src=img.src;box.showModal()}
const search=document.getElementById('search')
search.oninput=()=>{
 const hits=document.getElementById('hits'),term=search.value.trim().toLowerCase()
 hits.replaceChildren()
 if(!term)return
 for(const [url,name] of materials.filter(x=>x[2].toLowerCase().includes(term)).slice(0,8)){
  const link=document.createElement('a');link.href=url;link.textContent=name;hits.append(link)
 }
}
document.querySelectorAll('article h2,main section h2').forEach((h,i)=>{
 h.id='topic-'+i;const link=document.createElement('a');link.href='#'+h.id;link.textContent=h.textContent;document.getElementById('toc').append(link)
})
