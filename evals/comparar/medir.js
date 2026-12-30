// Mide webs generadas: marca, recursos propios y estructura. No puntúa el gusto: eso lo hace el juez a ciegas.
// Uso: node evals/comparar/medir.js SALIDA.json CARPETA_CAPTURAS nombre=caso=ruta/index.html ...
// Necesita Playwright con Chromium. La marca se lee de este mismo repositorio.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const RAIZ = path.resolve(__dirname, '../..'), M = path.join(RAIZ, 'marca');
const [salida, capturas, ...piezas] = process.argv.slice(2);
if (!piezas.length) { console.error('Faltan piezas: nombre=caso=ruta/index.html'); process.exit(1); }
fs.mkdirSync(capturas, { recursive: true });
const ESPERADOS = JSON.parse(fs.readFileSync(path.join(__dirname, 'recursos.json')));

// ---- Índice de la librería: SVG por el inicio de sus trazos, fotos por huella visual
const archivos = (d, ext) => fs.existsSync(d) ? fs.readdirSync(d, { recursive: true }).map(f => path.join(d, f)).filter(f => ext.test(f)) : [];
const trazos = s => [...s.matchAll(/\sd="([^"]+)"/g)].map(m => clave(m[1]));
const clave = d => d.replace(/[\s,]+/g, '').slice(0, 60);
const svgs = new Map();
for (const [tipo, dir] of [['logo', 'logos/svg'], ['icono', 'iconos'], ['ilustracion', 'ilustraciones']])
  for (const f of archivos(path.join(M, dir), /\.svg$/)) for (const k of trazos(fs.readFileSync(f, 'utf8'))) if (!svgs.has(k)) svgs.set(k, { tipo, nombre: path.basename(f, '.svg') });
const fotosLib = [];
for (const [tipo, dir] of [['foto-banco', 'skills/thc-fotos'], ['entrenador', 'skills/thc-entrenadores/fotos'], ['foto-ejemplo', 'fotografia'], ['logo', 'logos/png']])
  for (const f of archivos(path.join(M, dir), /\.(jpe?g|png|webp)$/i)) fotosLib.push({ tipo, nombre: path.parse(f).name, f });

const HUELLA = async src => { // dHash 16x16 sobre un lienzo
  const i = new Image(); i.src = src; try { await i.decode(); } catch { return null; }
  const c = document.createElement('canvas'); c.width = 17; c.height = 16; const x = c.getContext('2d');
  x.fillStyle = '#fff'; x.fillRect(0, 0, 17, 16); x.drawImage(i, 0, 0, 17, 16);
  const p = x.getImageData(0, 0, 17, 16).data; let h = ''; const g = n => p[n * 4] * .3 + p[n * 4 + 1] * .59 + p[n * 4 + 2] * .11;
  for (let y = 0; y < 16; y++) for (let k = 0; k < 16; k++) h += g(y * 17 + k) > g(y * 17 + k + 1) ? 1 : 0; return h;
};
const dist = (a, b) => { let n = 0; for (let i = 0; i < a.length; i++) n += a[i] !== b[i]; return n; };
const mime = f => /png$/i.test(f) ? 'image/png' : /webp$/i.test(f) ? 'image/webp' : /svg$/i.test(f) ? 'image/svg+xml' : 'image/jpeg';
const data = f => `data:${mime(f)};base64,` + fs.readFileSync(f).toString('base64');

const EN_PAGINA = () => {
  const PAL = { lima: [152, 218, 1], oscuro: [0, 49, 51], claro: [234, 255, 191], rosa: [232, 59, 131], amarillo: [255, 218, 35], negro: [28, 33, 37], grisosc: [92, 112, 105], grismed: [157, 175, 169], griscla: [199, 209, 206], sutil: [244, 246, 245], blanco: [255, 255, 255], sticky: [255, 243, 176] };
  const rgb = s => { const m = (s || '').match(/rgba?\(([^)]+)\)/); if (!m) return null; const v = m[1].split(/[ ,/]+/).map(Number); return v.length < 4 ? [...v, 1] : v; };
  const nombre = c => Object.keys(PAL).find(k => PAL[k].every((v, i) => Math.abs(v - c[i]) <= 1));
  const lum = c => { const f = c.slice(0, 3).map(v => (v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * f[0] + .7152 * f[1] + .0722 * f[2]; };
  const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + .05) / (y + .05); };
  const mezcla = (a, b) => a.slice(0, 3).map((v, i) => v * a[3] + b[i] * (1 - a[3])).concat(1);
  const fuera = {}, fuentes = {}, contraste = [], girados = []; let radios = 0, difusas = 0, manus = 0, textos = 0;
  const visible = (e, c, r) => r.bottom + scrollY > 0 && r.right > 0 && r.width > 1 && r.height > 1 && c.visibility !== 'hidden' && +c.opacity > .05 && !e.closest('[aria-hidden=true] noscript');
  const mal = (c, que, e) => { if (c && c[3] > .02 && !nombre(c)) { const k = `${que} rgb(${c.slice(0, 3).join(' ')})`; fuera[k] = (fuera[k] || 0) + 1; } };
  for (const e of document.querySelectorAll('body, body *')) {
    const c = getComputedStyle(e), r = e.getBoundingClientRect(); if (!visible(e, c, r) || e.closest('svg') && e.tagName !== 'svg') continue;
    const suyo = [...e.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()).map(n => n.textContent.trim()).join(' ');
    mal(rgb(c.backgroundColor), 'fondo', e);
    if (parseFloat(c.borderTopWidth)) mal(rgb(c.borderTopColor), 'borde', e);
    if (parseFloat(c.borderTopLeftRadius) > 0) radios++;
    const s = c.boxShadow.match(/(-?[\d.]+)px (-?[\d.]+)px ([\d.]+)px/); if (s && +s[3] > 0) difusas++;
    if (!suyo) continue; textos++;
    const col = rgb(c.color); mal(col, 'texto', e);
    const f = c.fontFamily.split(',')[0].replace(/["']/g, '').trim(); if (!/^(DM Sans|Permanent Marker)$/i.test(f)) fuentes[f] = (fuentes[f] || 0) + 1;
    if (/permanent/i.test(f)) manus++;
    for (let p = e; p && p !== document.body; p = p.parentElement) { const t = getComputedStyle(p); const m = t.transform.match(/^matrix\(([^)]+)\)/); const g = (m ? Math.atan2(+m[1].split(',')[1], +m[1].split(',')[0]) * 180 / Math.PI : 0) + (parseFloat(t.rotate) || 0); if (Math.abs(g) > .5) { girados.push(suyo.slice(0, 40)); break; } }
    let b = null, capas = [], imagen = false; for (let p = e; p; p = p.parentElement) { const t = getComputedStyle(p); if (/url\(/.test(t.backgroundImage)) { imagen = true; break; } if (['absolute', 'fixed'].includes(t.position) && !(rgb(t.backgroundColor)?.[3] > .9)) { imagen = true; break; } const v = rgb(t.backgroundColor); if (v && v[3] > .02) { if (v[3] > .98) { b = v; break; } capas.unshift(v); } }
    if (imagen || !col) continue; b = b || [255, 255, 255, 1]; for (const k of capas) b = mezcla(k, b);
    const t = parseFloat(c.fontSize), grande = t >= 24 || t >= 18.66 && +c.fontWeight >= 700, q = ratio(mezcla(col, b), b);
    if (q < (grande ? 3 : 4.5) - .05 && !e.closest('[disabled]')) contraste.push(`${suyo.slice(0, 40)} (${q.toFixed(1)}:1)`);
  }
  // Estructura: bandas a todo el ancho, de arriba abajo
  const W = innerWidth, todas = [...document.querySelectorAll('header,section,footer,main>*,body>*,article,form')].filter(e => { const r = e.getBoundingClientRect(); return r.width > W * .85 && r.height > 60 && getComputedStyle(e).position !== 'fixed'; });
  const hojas = todas.filter(e => !todas.some(o => o !== e && e.contains(o) && o.getBoundingClientRect().height < e.getBoundingClientRect().height * .97));
  const bandas = hojas.map(e => { const r = e.getBoundingClientRect(); let p = e, b = null; while (p && !b) { const v = rgb(getComputedStyle(p).backgroundColor); if (v && v[3] > .5) b = v; p = p.parentElement; }
    const h = [...e.querySelectorAll('h1,h2,h3,p,span,div,time,strong')].filter(x => [...x.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())).map(x => ({ x, t: parseFloat(getComputedStyle(x).fontSize), r: x.getBoundingClientRect() })).filter(o => o.r.width > 1).sort((a, b) => b.t - a.t)[0];
    const ant = h && [...e.querySelectorAll('*')].some(x => /permanent/i.test(getComputedStyle(x).fontFamily) && x.textContent.trim() && !h.x.contains(x) && x.getBoundingClientRect().bottom <= h.r.top + 12 && h.r.top - x.getBoundingClientRect().bottom < 60);
    let cols = 1; for (const x of [e, ...e.querySelectorAll('*')]) { const hs = [...x.children].map(k => k.getBoundingClientRect()).filter(k => k.width > 120 && k.height > 60); if (hs.length > 1) { const f = hs.filter(k => Math.abs(k.top - hs[0].top) < 12).length; cols = Math.max(cols, f); } }
    return { y: Math.round(r.top + scrollY), alto: r.height < 250 ? 'bajo' : r.height < 700 ? 'medio' : 'alto', fondo: b ? nombre(b) || 'otro' : 'blanco', cols: Math.min(cols, 5), titular: !h ? 0 : h.t < 30 ? 1 : h.t < 50 ? 2 : h.t < 90 ? 3 : 4, rotulo: !!ant, centrado: !!h && getComputedStyle(h.x).textAlign === 'center', foto: !!e.querySelector('img:not([src*=".svg"]):not([src^="data:image/svg"])') || [e, ...e.querySelectorAll('*')].some(x => /url\(/.test(getComputedStyle(x).backgroundImage)) }; }).sort((a, b) => a.y - b.y);
  // Imágenes y trazos que se ven
  const imgs = new Set(), rotas = []; for (const i of document.images) { const r = i.getBoundingClientRect(); if (r.width < 4) continue; if (!i.naturalWidth) rotas.push(i.getAttribute('src').slice(0, 80)); else imgs.add(i.currentSrc || i.src); }
  for (const e of document.querySelectorAll('*')) for (const ps of [null, '::before', '::after']) { const c = getComputedStyle(e, ps); for (const p of [c.backgroundImage, c.maskImage, c.webkitMaskImage]) for (const m of (p || '').matchAll(/url\("?([^")]+)"?\)/g)) imgs.add(m[1]); }
  const ds = []; for (const s of document.querySelectorAll('svg')) { const r = s.getBoundingClientRect(); if (r.width < 4 || r.height < 4) continue; const grupo = [...s.querySelectorAll('path')].filter(p => !p.closest('symbol,defs')).map(p => p.getAttribute('d')); for (const u of s.querySelectorAll('use')) { const id = (u.getAttribute('href') || u.getAttribute('xlink:href') || '').split('#')[1]; const t = id && document.getElementById(id); if (t) for (const p of t.matches('path') ? [t] : t.querySelectorAll('path')) grupo.push(p.getAttribute('d')); } if (grupo.length) ds.push(grupo.filter(Boolean)); }
  return { fuera, fuentes, contraste, girados, radios, difusas, manus, textos, rotas, bandas, imgs: [...imgs], ds, maxTexto: Math.max(0, ...[...document.querySelectorAll('body *')].filter(e => [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && e.getBoundingClientRect().width > 1).map(e => parseFloat(getComputedStyle(e).fontSize))) };
};

(async () => {
  const nav = await chromium.launch(), aux = await nav.newPage();
  for (const f of fotosLib) f.h = await aux.evaluate(HUELLA, data(f.f));
  const F = path.join(M, 'fuentes/web/'); let css = '';
  for (const w of [400, 500, 600, 700]) css += `@font-face{font-family:"DM Sans";font-weight:${w};src:url(${`data:font/woff2;base64,` + fs.readFileSync(F + `dm-sans-${w}.woff2`).toString('base64')})}`;
  css += `@font-face{font-family:"Permanent Marker";src:url(data:font/woff2;base64,${fs.readFileSync(F + 'permanent-marker-400.woff2').toString('base64')})}`;
  const res = {};
  for (const p of piezas) {
    const [nom, caso, ruta] = p.split('='); const abrir = async (w, h) => { const g = await nav.newPage({ viewport: { width: w, height: h }, reducedMotion: 'reduce' }); await g.route(/^https?:/, r => r.abort()); await g.goto('file://' + path.resolve(ruta)); await g.addStyleTag({ content: css }); const H = await g.evaluate(() => document.documentElement.scrollHeight); for (let y = 0; y < H; y += 500) { await g.evaluate(y => scrollTo(0, y), y); await g.waitForTimeout(50); } await g.evaluate(() => scrollTo(0, 0)); await g.waitForTimeout(400); return g; };
    let g = await abrir(1280, 800); await g.screenshot({ path: `${capturas}/${nom}-pantalla1.png` }); await g.screenshot({ path: `${capturas}/${nom}-escritorio.png`, fullPage: true });
    const d = await g.evaluate(EN_PAGINA); await g.close();
    g = await abrir(390, 844); await g.screenshot({ path: `${capturas}/${nom}-movil.png`, fullPage: true }); const ancho = await g.evaluate(() => document.documentElement.scrollWidth); await g.close();
    const rec = {}, ajenas = []; const pon = (t, n) => (rec[t] = rec[t] || new Set()).add(n);
    const porTrazos = grupo => { const x = grupo.map(k => svgs.get(clave(k))).find(Boolean); if (x) pon(x.tipo, x.nombre); return !!x; };
    let dibujosPropios = 0; for (const grupo of d.ds) if (!porTrazos(grupo)) dibujosPropios++;
    for (const u of d.imgs) { let buf; try { buf = u.startsWith('data:') ? Buffer.from(u.split(',').slice(1).join(','), /;base64/.test(u.split(',')[0]) ? 'base64' : undefined) : fs.readFileSync(new URL(u)); } catch { continue; }
      let s = buf.toString('utf8'); if (/%3Csvg|%3csvg/.test(s)) s = decodeURIComponent(s); if (/<svg/.test(s.slice(0, 600))) { if (!porTrazos(trazos(s.replace(/'/g, '"')))) dibujosPropios++; continue; }
      const uri = u.startsWith('data:') ? u : data(new URL(u).pathname); const h = await aux.evaluate(HUELLA, uri); if (!h) continue;
      const [q, x] = fotosLib.filter(f => f.h).map(f => [dist(h, f.h), f]).sort((a, b) => a[0] - b[0])[0]; if (q <= 40) pon(x.tipo, x.nombre); else ajenas.push(u.slice(0, 80)); }
    const esp = ESPERADOS[caso] || [], usados = Object.fromEntries(Object.entries(rec).map(([k, v]) => [k, [...v]]));
    const fallos = { 'colores fuera de paleta': Object.keys(d.fuera).length, 'fuentes ajenas': Object.keys(d.fuentes).length, 'contraste insuficiente': d.contraste.length, 'texto girado': d.girados.length, 'desborde en móvil': ancho > 391 ? 1 : 0, 'imágenes rotas': d.rotas.length, 'imágenes fuera de la librería': ajenas.length, 'sombras difuminadas': d.difusas };
    res[nom] = { caso, fallos, marca: Object.values(fallos).filter(v => !v).length + '/' + Object.keys(fallos).length, recursos: { esperados: esp, faltan: esp.filter(t => !usados[t]), usados, dibujosPropios }, detalle: { fuera: d.fuera, fuentes: d.fuentes, contraste: d.contraste.slice(0, 12), girados: d.girados, rotas: d.rotas, ajenas, manuscritos: d.manus, radios: d.radios, maxTexto: d.maxTexto }, bandas: d.bandas };
    console.log(nom, res[nom].marca, 'faltan:', res[nom].recursos.faltan.join(',') || '-', JSON.stringify(Object.fromEntries(Object.entries(fallos).filter(([, v]) => v))));
  }
  await nav.close();
  fs.writeFileSync(salida, JSON.stringify(res, null, 1));
})();
