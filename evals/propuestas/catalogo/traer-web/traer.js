// Trae páginas compiladas de la web a la skill: HTML sin scripts, solo el CSS que usa cada página y fotos reducidas.
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),pa=require('path');
const [,,B,OUT]=process.argv;
const PAG={inicio:'',curso:'curso-digital-product-manager',empresas:'empresas',blog:'blog',articulo:'que-es-un-product-manager',contacto:'contacto',evento:'product-data-days-inscripcion',recurso:'playbook-product-manager',equipo:'quienes-somos'};
const lee=f=>JSON.parse(fs.readFileSync(pa.join(__dirname,f),'utf8'));
if(!fs.existsSync(pa.join(__dirname,'limpieza.local.json'))){console.error('Falta limpieza.local.json (nombres y clientes que se sustituyen). Ver README.md.');process.exit(1)}
const LIMPIA=[...lee('limpieza.local.json'),...lee('limpieza.json')];
const T={'.html':'text/html','.css':'text/css','.js':'text/javascript','.svg':'image/svg+xml'};
const srv=http.createServer((q,r)=>{let f=pa.join(B,decodeURIComponent(q.url.split('?')[0]));if(fs.existsSync(f)&&fs.statSync(f).isDirectory())f+='/index.html';if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[pa.extname(f)]||'application/octet-stream'});r.end(fs.readFileSync(f))}).listen(8102,async()=>{
const b=await chromium.launch();fs.mkdirSync(OUT+'/orig',{recursive:true});const imgs=new Set(),usados=new Set();
for(const [n,u] of Object.entries(PAG)){const p=await b.newPage({viewport:{width:1280,height:800},reducedMotion:'reduce'});
const crudo=fs.readFileSync(pa.join(B,u,'index.html'),'utf8');const js=[...crudo.matchAll(/<script[^>]*src="\/(app|interiors|blog|video-embed|scroll-motion)\.js"/g)].map(m=>m[1]);const propio=[...crudo.matchAll(/<script(?![^>]*(src=|json))[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[2]).join('\n');await p.goto('http://localhost:8102/'+u+(u?'/':''));await p.waitForTimeout(400);
const cod=js.map(x=>fs.readFileSync(pa.join(B,x+'.js'),'utf8')).join('')+propio;const est=[...new Set([...cod.matchAll(/classList\.\w+\(([^)]*)\)|className\s*=\s*([^;]+)/g)].flatMap(m=>[...(m[1]||m[2]).matchAll(/['"`]([\w -]+)['"`]/g)].flatMap(x=>x[1].split(' '))).filter(Boolean))];const o=await p.evaluate(([PAG,est,LIMPIA])=>{const EST=new RegExp('\\.(?:'+['is-[\\w-]+',...est].join('|')+')(?![\\w-])','g');
 document.querySelectorAll('script,noscript,template,iframe,link[rel=preload],[class*=aviso],[class*=announcement],[class*=promo-bar]').forEach(e=>e.remove());
 const usa=s=>{const l=s.replace(EST,'').replace(/\[(open|hidden|inert|aria-[\w-]+(=[^\]]+)?)\]/g,'').replace(/::?(hover|focus|focus-visible|focus-within|active|visited|before|after|placeholder|marker|selection|checked|disabled|invalid|open|target|-webkit-[\w-]+|-moz-[\w-]+|file-selector-button|backdrop)(\([^)]*\))?/g,'').trim();try{return !l||/[>+~]$/.test(l)||!!document.querySelector(l)}catch{return true}};
 const rec=rs=>[...rs].map(r=>{if(r.selectorText!==undefined){const k=r.selectorText.split(/,(?![^(]*\))/).filter(usa);return k.length&&r.style.length?k.join(',').trim()+' { '+r.style.cssText+' }':''}
  if(r.cssRules&&r.conditionText!==undefined){const x=rec(r.cssRules);return x?`@${r.constructor.name.includes('Supports')?'supports':'media'} ${r.conditionText} {\n${x}\n}`:''}
  if(r instanceof CSSFontFaceRule||r instanceof CSSImportRule)return '';return r.cssText}).filter(Boolean).join('\n');
 const css=[...document.styleSheets].map(s=>{try{return rec(s.cssRules)}catch{return ''}}).join('\n');
 const im=new Set();
 document.querySelectorAll('img').forEach(i=>{im.add(new URL(i.currentSrc||i.src).pathname);i.setAttribute('src','img/'+new URL(i.currentSrc||i.src).pathname.split('/').pop());['srcset','sizes','loading','decoding','fetchpriority'].forEach(a=>i.removeAttribute(a))});
 
 // Limpieza: nada de contactos, nombres, clientes, formularios activos ni atributos internos.
 const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT|NodeFilter.SHOW_COMMENT),nodos=[];while(w.nextNode())nodos.push(w.currentNode);
 const cambia=t=>{for(const [a,b] of LIMPIA)t=t.replace(new RegExp(a,'g'),b);return t};
 for(const x of nodos){if(x.nodeType===8)x.remove();else if(x.data.trim())x.data=cambia(x.data)}
 const cssTxt=[...document.styleSheets].map(s=>{try{return [...s.cssRules].map(r=>r.cssText).join('')}catch{return ''}}).join('');
 document.querySelectorAll('body, body *').forEach(e=>{for(const a of [...e.attributes]){const n=a.name;
  if(n.startsWith('on')||['action','method','name','target','rel','autocomplete','download','ping'].includes(n)||(n.startsWith('data-')&&!cssTxt.includes('['+n)))e.removeAttribute(n);
  else if(['alt','title','aria-label','placeholder','value'].includes(n))e.setAttribute(n,cambia(a.value));
  else if(n==='href'&&/^(https?:|mailto:|tel:|\/\/)/.test(a.value))e.setAttribute('href','#')}});
 document.querySelectorAll('[style*="/assets/empresas/"]').forEach(e=>{const t=document.createElement('b');t.textContent='Empresa';e.replaceWith(t)});
 document.querySelectorAll('input[type=hidden]').forEach(e=>e.remove());
 document.querySelectorAll('.con-js').forEach(e=>e.classList.remove('con-js'));document.querySelectorAll('source').forEach(e=>e.remove());
 document.querySelectorAll('link,meta,style').forEach(e=>{if(!/charset|viewport/.test(e.outerHTML.slice(0,60)))e.remove()});
 document.querySelectorAll('a[href^="/"]').forEach(a=>{const h=a.getAttribute('href');a.setAttribute('href',PAG[h.replace(/[#?].*/,'').replace(/^\/|\/$/g,'')]||'#')});return {css,html:document.documentElement.outerHTML,im:[...im],top:''}},[Object.fromEntries(Object.entries(PAG).map(([a,c])=>[c,a+'.html'])),est,LIMPIA]);
o.css=o.css.replace(/url\("?(\/assets\/[^")]+)"?\)/g,(_,f)=>{o.im.push(f);return `url("img/${f.split('/').pop()}")`});o.html=o.html.replace(/\/assets\/[\w.\/-]+/g,f=>{o.im.push(f);return 'img/'+f.split('/').pop()});o.im.forEach(i=>imgs.add(i));
fs.writeFileSync(`${OUT}/${n}.css`,o.css+'\n');
const h=o.html.replace(/<title>.*?<\/title>/s,'').replace(/>(<(?:section|article|header|footer|main|aside|nav|details|ul|li|form|figure|h[1-4]|div|p)\b)/g,'>\n$1').replace('</head>',`<title>${n}</title>\n<link rel="stylesheet" href="fuentes.css">\n<link rel="stylesheet" href="${n}.css">\n</head>`).replace('</body>',()=>''+'</body>');
fs.writeFileSync(`${OUT}/${n}.html`,'<!doctype html>\n'+h);console.log(n,o.css.length,h.length);await p.close()}
for(const i of imgs){const f=pa.join(B,decodeURIComponent(i));if(fs.existsSync(f))fs.copyFileSync(f,OUT+'/orig/'+pa.basename(f));else console.log('falta',i)}
await b.close();srv.close()})
