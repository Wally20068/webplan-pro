(() => {
  // Menú móvil accesible
  const toggle = document.querySelector('.nav-toggle');
  const nav = document.getElementById('nav');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
    });
  }

  // Interacción de prueba
  const btn = document.getElementById('testBtn');
  const msg = document.getElementById('testMsg');
  if (btn && msg) {
    btn.addEventListener('click', () => {
      msg.classList.remove('visually-hidden');
      msg.textContent = '✔ Interacción correcta (evento click y rol status anunciado).';
      setTimeout(() => msg.classList.add('visually-hidden'), 2500);
    });
  }

  // IntersectionObserver: revela bloques al hacer scroll
  const io = new IntersectionObserver((entries) => {
    entries.forEach(e => { if (e.isIntersecting) e.target.classList.add('in'); });
  }, { threshold: 0.12 });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));

  // Botón volver arriba
  const toTop = document.getElementById('toTop');
  window.addEventListener('scroll', () => {
    if (window.scrollY > 600) toTop.classList.add('show'); else toTop.classList.remove('show');
  });
  toTop?.addEventListener('click', () => window.scrollTo({ top:0, behavior:'smooth' }));

  // Enlaces externos seguros (demo de validación básica)
  document.querySelectorAll('a[target="_blank"]').forEach(a => {
    if (!a.hasAttribute('rel')) a.setAttribute('rel','noopener');
  });
})();
