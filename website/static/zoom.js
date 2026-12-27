document.addEventListener('click', event => {
  const picture=event.target.closest('article img');
  if (!picture) return;
  event.preventDefault();
  const box=document.createElement('dialog');
  box.className='zoomable';
  const close=document.createElement('button');
  close.textContent=location.pathname.includes('/zh/')?'关闭 ×':'Close ×';
  const image=new Image();
  image.src=picture.currentSrc || picture.src;
  image.alt=picture.alt;
  box.append(close,image);
  document.body.append(box);
  box.onclick=()=>box.close();
  box.onclose=()=>{box.remove();picture.focus()};
  box.showModal();
});
