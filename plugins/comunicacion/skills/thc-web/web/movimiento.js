// Movimiento e interacción de la web de The Hero Camp, en un archivo sin dependencias.
// Cada bloque se activa solo si su elemento está en la página. Sin JavaScript, o con «reducir movimiento», se ve lo mismo y quieto.
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches, observa = 'IntersectionObserver' in window;

  // Los bloques suben y aparecen al entrar en pantalla.
  if (!quieto && observa) {
    const css = document.createElement('style');
    css.textContent = '.aparece{opacity:0;transform:translateY(22px);transition:opacity .6s cubic-bezier(.2,.7,.2,1),transform .6s cubic-bezier(.2,.7,.2,1);transition-delay:calc(var(--i,0)*70ms)}.aparece.visto{opacity:1;transform:none}';
    document.head.append(css);
    const ojo = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      const el = e.target; ojo.unobserve(el); el.classList.add('visto');
      setTimeout(() => el.classList.remove('aparece', 'visto'), 1300);
    }), { rootMargin: '0px 0px -8% 0px' });
    $$('.v2-cabecera,.v2-fija,.v2-programa,.v2-pasos>*,.v2-evento,.v2-casos,.v2-contacto-caja,.section-heading,.teacher,.benefit,.fit-grid,.certificate,.review,.method,.service-row,.contact-panel,.cx-personas>*,.cx-foto-lista>*,.cx-pedir')
      .filter(b => b.getBoundingClientRect().top > innerHeight).forEach(b => {
        const i = [...b.parentElement.children].filter(h => h.className === b.className).indexOf(b);
        b.style.setProperty('--i', Math.min(Math.max(i, 0), 5)); b.classList.add('aparece'); ojo.observe(b);
      });

    // Las cifras cuentan al aparecer. Solo números sencillos: fechas y horas no se tocan.
    const cuenta = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      const el = e.target, txt = el.textContent, m = txt.match(/\d+([.,]\d{1,2})?/); cuenta.unobserve(el);
      if (!m || !/^\D*\d+([.,]\d{1,2})?[^\d\w]*$/.test(txt)) return;
      const dec = (m[0].split(/[.,]/)[1] || '').length, sep = m[0].includes(',') ? ',' : '.', fin = parseFloat(m[0].replace(',', '.')), t0 = performance.now();
      const paso = t => { const k = Math.min(1, Math.max(0, t - t0) / 1200); el.textContent = k < 1 ? txt.replace(m[0], (fin * (1 - (1 - k) ** 3)).toFixed(dec).replace('.', sep)) : txt; if (k < 1) requestAnimationFrame(paso); };
      requestAnimationFrame(paso);
    }), { threshold: .6 });
    $$('.v2-cifras dd').forEach(e => cuenta.observe(e));
  }

  // Pestañas de casos (inicio y empresas).
  $$('.v2-casos-lista,.case-tabs').forEach(lista => {
    const t = $$('[role=tab]', lista);
    const abre = x => t.forEach(p => { const si = p === x; p.setAttribute('aria-selected', si); p.tabIndex = si ? 0 : -1; const c = document.getElementById(p.getAttribute('aria-controls')); if (c) c.hidden = !si; });
    t.forEach((x, i) => {
      x.addEventListener('click', () => abre(x));
      x.addEventListener('keydown', e => { const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key]; if (!d) return; e.preventDefault(); const n = t[(i + d + t.length) % t.length]; abre(n); n.focus(); });
    });
  });

  // Conmutador de dos públicos: el botón número n muestra el texto número n de la caja.
  $$('.v2-conmutador').forEach(c => {
    const b = $$('button', c), v = $$('.v2-contacto-texto', c.closest('section') || document);
    b.forEach((x, i) => x.addEventListener('click', () => { b.forEach(y => y.setAttribute('aria-pressed', y === x)); if (v.length === b.length) v.forEach((y, j) => { y.hidden = i !== j; }); }));
  });

  // Filtros de programas: data-para en el chip, con el id de la tarjeta que recomienda. Sin data-para, se ven todas igual.
  $$('.v2-perfiles').forEach(f => $$('.v2-chip', f).forEach(b => b.addEventListener('click', () => {
    $$('.v2-chip', f).forEach(x => x.setAttribute('aria-pressed', x === b));
    const r = $('.v2-programas', f.closest('section') || document); if (!r) return;
    r.classList.toggle('eligiendo', !!b.dataset.para);
    $$('.v2-programa', r).forEach(p => { const si = p.id === b.dataset.para; p.classList.toggle('elegido', si); const g = $('.v2-recomendado', p); if (g) g.hidden = !si; });
  })));

  // Carril de retratos: flechas y barra de progreso.
  $$('.v2-carril').forEach(carril => {
    const s = carril.closest('section') || document, barra = $('.v2-progreso > *', s), f = $$('.v2-flechas button', s);
    const pinta = () => {
      const max = carril.scrollWidth - carril.clientWidth, a = Math.max(12, carril.clientWidth / carril.scrollWidth * 100);
      if (barra) { barra.style.width = a + '%'; barra.style.left = (max > 0 ? carril.scrollLeft / max : 0) * (100 - a) + '%'; }
      if (f[0]) f[0].disabled = carril.scrollLeft < 4;
      if (f[1]) f[1].disabled = carril.scrollLeft > max - 4;
    };
    carril.addEventListener('scroll', pinta, { passive: true }); addEventListener('resize', pinta); pinta();
    f.forEach((x, i) => x.addEventListener('click', () => carril.scrollBy({ left: (i ? 1 : -1) * carril.clientWidth * .8, behavior: quieto ? 'auto' : 'smooth' })));
  });

  // Menú de secciones de la ficha: marca la que se está leyendo.
  const enlaces = $$('.course-nav a[href^="#"]');
  if (enlaces.length && observa) {
    const ojo = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) enlaces.forEach(a => decodeURIComponent(a.hash.slice(1)) === e.target.id ? a.setAttribute('aria-current', 'location') : a.removeAttribute('aria-current')); }), { rootMargin: '-20% 0px -60% 0px' });
    enlaces.forEach(a => { const s = document.getElementById(decodeURIComponent(a.hash.slice(1))); if (s) ojo.observe(s); });
  }

  // Menús de programas y de móvil.
  const abreCierra = (boton, panel, velo) => {
    if (!boton || !panel) return;
    const pon = si => { panel.hidden = !si; if (velo) velo.hidden = !si; boton.setAttribute('aria-expanded', si); };
    boton.addEventListener('click', () => pon(panel.hidden)); velo?.addEventListener('click', () => pon(false));
    $$('a', panel).forEach(a => a.addEventListener('click', () => pon(false)));
    addEventListener('keydown', e => { if (e.key === 'Escape' && !panel.hidden) { pon(false); boton.focus(); } });
  };
  abreCierra($('.v2-nav-boton'), $('.v2-mega'), $('.v2-velo'));
  abreCierra($('.v2-hamb'), $('.v2-movil'));
  const m = $('.mobile-menu'), nav = $('#nav-links');
  if (m && nav) m.addEventListener('click', () => m.setAttribute('aria-expanded', nav.classList.toggle('is-open')));

  // Cuenta atrás: un elemento con data-hasta="2027-01-15T10:00:00+01:00" y, dentro, [data-d], [data-h] y [data-m].
  $$('[data-hasta]').forEach(c => {
    const fin = new Date(c.dataset.hasta), pinta = () => { const s = Math.max(0, fin - Date.now()) / 6e4; [['[data-d]', s / 1440], ['[data-h]', s / 60 % 24], ['[data-m]', s % 60]].forEach(([q, n]) => { const e = $(q, c); if (e) e.textContent = Math.floor(n); }); };
    pinta(); setInterval(pinta, 2e4);
  });
})();
