(() => {
  const toggle = document.querySelector('.nav-toggle');
  const nav = document.getElementById('nav');
  if(toggle && nav){
    toggle.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
    });
  }

  const btn=document.getElementById('testBtn');
  const msg=document.getElementById('testMsg');
  if(btn&&msg){
    btn.addEventListener('click',()=>{
      msg.classList.remove('visually-hidden');
      msg.textContent='✔ Interacción ejecutada correctamente.';
      setTimeout(()=>msg.classList.add('visually-hidden'),2500);
    });
  }

  // Enlaces externos seguros
  document.querySelectorAll('a[target=""_blank""]').forEach(a=>a.setAttribute('rel','noopener'));
})();
