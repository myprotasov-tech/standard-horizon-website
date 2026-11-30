(function(){
  'use strict';
  if(document.querySelector('.back-to-top'))return;
  const button=document.createElement('button');
  button.type='button';
  button.className='back-to-top';
  button.setAttribute('aria-label','Наверх');
  button.setAttribute('title','Наверх');
  button.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 19V5M5 12l7-7 7 7"/></svg>';
  document.body.appendChild(button);
  const darkSections=[...document.querySelectorAll('.footer, section.about')];
  const update=()=>{
    button.classList.toggle('is-visible',window.scrollY>120);
    const rect=button.getBoundingClientRect();
    const x=rect.left+rect.width/2;
    const y=rect.top+rect.height/2;
    button.classList.toggle('over-footer',darkSections.some(section=>{
      const bounds=section.getBoundingClientRect();
      return x>=bounds.left&&x<=bounds.right&&y>=bounds.top&&y<=bounds.bottom;
    }));
  };
  window.addEventListener('scroll',update,{passive:true});
  window.addEventListener('pageshow',update);
  window.addEventListener('resize',update,{passive:true});
  update();
  button.addEventListener('click',()=>window.scrollTo({top:0,behavior:window.matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}));
})();
