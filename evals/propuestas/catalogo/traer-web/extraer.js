// Saca cada componente de las páginas ya limpias a un archivo del catálogo. Uso: node extraer.js PAGINAS CATALOGO/componentes
const {chromium}=require('playwright'),fs=require('fs'),pa=require('path');const [,,P,D]=process.argv;
const L=JSON.parse(fs.readFileSync(pa.join(__dirname,'componentes.json')));
(async()=>{const b=await chromium.launch(),ab={};
for(const [id,nombre,familia,pag,sel,sirve,pide,varia] of L){if(pag==='propio')continue;
 if(!ab[pag]){ab[pag]=await b.newPage();await ab[pag].goto('file://'+pa.resolve(P)+'/'+pag+'.html')}
 const h=await ab[pag].evaluate(([s,pag])=>{const e=document.querySelector(s);if(!e)return null;const c=e.cloneNode(true);
  const G=[['.v2-carril',8],['.brand-track',12],['.post-list',3],['.course-teachers',6],['.session',0],['.agenda-list',4],['.v2-muro-col > div',10]];
  for(const [q,n] of G)if(n)for(const x of [c,...c.querySelectorAll('*')])if(x.matches(q))[...x.children].slice(n).forEach(y=>y.remove());
  if(c.matches('.page-agenda'))c.querySelectorAll('.agenda-list').forEach((x,i)=>{if(i){x.previousElementSibling?.remove();x.remove()}});
  c.querySelectorAll('.download-strip').forEach(x=>{if(!s.includes('download'))x.remove()});
  if(s==='div.course-layout'){c.querySelectorAll('.course-section').forEach((x,i)=>{if(i)x.remove()})}
  // Contexto: sin sus antecesores, estas clases no se aplican.
  let r=c;for(let a=e.parentElement;a&&a.tagName!=='MAIN'&&a.tagName!=='BODY';a=a.parentElement){const k=a.cloneNode(false);if(k.matches('.course-layout'))k.className='wrap suelto';if(k.matches('.course-content'))continue;k.removeAttribute('id');k.append(r);r=k}
  return r.outerHTML},[sel,pag]);
 if(!h){console.log('FALTA',id,sel);continue}
 const t=h.replace(/>(<(?:section|article|header|footer|aside|nav|details|ul|ol|li|dl|form|figure|h[1-4]|div|p)\b)/g,'>\n$1').replace(/\n\s*\n+/g,'\n');
 fs.writeFileSync(`${D}/${id}.html`,`<!--\nnombre: ${nombre}\nfamilia: ${familia}\nsirve: ${sirve}\npide: ${pide}\nvaria: ${varia}\norigen: web/${pag}\n-->\n${t}\n`)}
await b.close()})()
