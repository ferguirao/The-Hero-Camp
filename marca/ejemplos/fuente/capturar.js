const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:1});
const path=require('path');const dir=path.resolve(__dirname,'..');
for(const n of ['combinaciones-por-fondo','jerarquia-tipografica','si-y-no','secuencia','imagenes-en-composicion','elementos-web','fotografia-tratamiento','fotografia-layouts','ilustraciones-de-linea','logo','iconografia']){
 await p.setViewportSize({width:1536,height:800});
 await p.goto('file://'+dir+'/fuente/'+n+'.html');await p.waitForTimeout(400);
 const el=await p.$('body');await el.screenshot({path:dir+'/'+n+'.png'});}
await p.setViewportSize({width:1536,height:800});
await p.goto('file://'+dir+'/fuente/hoja-linea.html');await p.waitForTimeout(400);
await (await p.$('body')).screenshot({path:path.resolve(dir,'../ilustraciones/_hoja-linea.png')});
// hoja del subconjunto de iconos
await p.setViewportSize({width:1200,height:800});
await p.goto('file://'+path.resolve(dir,'..','iconos','fuente-hoja.html'));await p.waitForTimeout(400);
await (await p.$('body')).screenshot({path:path.resolve(dir,'..','iconos','_hoja.png')});
await b.close();})();
