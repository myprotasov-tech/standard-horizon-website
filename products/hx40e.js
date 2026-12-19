
(function(){
 const root=document.querySelector('.hx-details');if(!root)return;
 const tabs=[...root.querySelectorAll('[role="tab"]')];
 const panels=[...root.querySelectorAll('[role="tabpanel"]')];
 function activate(id,updateHash){
  if(!panels.some(p=>p.id===id))return;
  tabs.forEach(t=>{let active=t.getAttribute('aria-controls')===id;t.setAttribute('aria-selected',String(active));t.tabIndex=active?0:-1});
  panels.forEach(p=>{p.hidden=p.id!==id});
  if(updateHash)history.replaceState(null,'','#'+id);
 }
 tabs.forEach((t,i)=>{
  t.addEventListener('click',e=>{e.preventDefault();activate(t.getAttribute('aria-controls'),true)});
  t.addEventListener('keydown',e=>{if(!['ArrowRight','ArrowLeft','Home','End'].includes(e.key))return;e.preventDefault();let n=e.key==='Home'?0:e.key==='End'?tabs.length-1:(i+(e.key==='ArrowRight'?1:-1)+tabs.length)%tabs.length;tabs[n].focus();activate(tabs[n].getAttribute('aria-controls'),true)});
 });
 activate(location.hash.slice(1)||'about',false);
 window.addEventListener('hashchange',()=>activate(location.hash.slice(1)||'about',false));
})();



/* Directus progressive enhancement: keep the approved static content as fallback. */
(function(){
 const description=document.querySelector('#about');
 const specs=document.querySelector('#specs .hx-spec-table tbody');
 const lead=document.querySelector('.hx-copy .hx-lead');
 const photo=document.querySelector('.hx-photo img');
 if(!description&&!specs)return;
 const endpoint='https://cms.standardhorizon.ru/items/products?filter%5Bslug%5D%5B_eq%5D=hx40e&fields=model,slug,status,body,specifications,description,main_image';
 const controller=new AbortController();
 const timeout=setTimeout(()=>controller.abort(),6000);
 fetch(endpoint,{signal:controller.signal,credentials:'omit'})
  .then(response=>{if(!response.ok)throw new Error('CMS HTTP '+response.status);return response.json()})
  .then(json=>{
   const item=Array.isArray(json.data)?json.data.find(p=>p.slug==='hx40e'&&p.status==='published'):null;
   if(!item)return;
   if(lead&&typeof item.description==='string'&&item.description.trim()){
    lead.textContent=item.description.trim();
   }
   if(photo&&typeof item.main_image==='string'&&/^[0-9a-f-]{36}$/i.test(item.main_image)){
    const imageUrl='https://cms.standardhorizon.ru/assets/'+encodeURIComponent(item.main_image);
    const preload=new Image();
    preload.onload=()=>{photo.src=imageUrl};
    preload.src=imageUrl;
   }
   if(description&&typeof item.body==='string'&&item.body.trim()){
    // The CMS content is authored by trusted site editors. Keep the existing tab heading.
    const wrapper=document.createElement('div');
    wrapper.innerHTML=item.body;
    if(wrapper.querySelector('p,ul,ol,h3,h4')){
     description.replaceChildren(description.querySelector('h2').cloneNode(true),...Array.from(wrapper.childNodes));
    }
   }
   if(specs&&typeof item.specifications==='string'&&item.specifications.trim()){
    const lines=item.specifications.split(/\r?\n/).map(s=>s.trim()).filter(Boolean);
    const rows=[];
    for(const line of lines){
     const separator=line.indexOf(':');
     if(separator<1)continue;
     const th=document.createElement('th');th.scope='row';th.textContent=line.slice(0,separator).trim();
     const td=document.createElement('td');td.textContent=line.slice(separator+1).trim();
     const tr=document.createElement('tr');tr.append(th,td);rows.push(tr);
    }
    if(rows.length>=10)specs.replaceChildren(...rows);
   }
  })
  .catch(error=>console.info('HX40E: static content fallback',error.message))
  .finally(()=>clearTimeout(timeout));
})();
