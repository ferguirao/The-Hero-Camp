// Renderiza cada página HTML a un PDF de una sola hoja, al tamaño de su contenido.
// Uso: node renderizar.js lista.json   (lista: [{"html": ruta, "pdf": ruta, "raster": bool}, ...])
// raster: las láminas con fotos y filtros (B/N, velos) pesan decenas de MB en vectorial;
// se capturan a 2x en JPEG y se meten como imagen.
const {chromium} = require('playwright');
const fs = require('fs');
(async () => {
  const lista = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch();
  const p = await b.newPage();
  const q = await b.newPage({deviceScaleFactor: 2});
  await p.emulateMedia({media: 'screen'});
  for (const {html, pdf, raster} of lista) {
    await p.setViewportSize({width: 1536, height: 864});
    await p.goto('file://' + html);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    const {w, h} = await p.evaluate(() => {
      const r = document.body.getBoundingClientRect();
      return {w: Math.ceil(r.width), h: Math.ceil(Math.max(r.height, document.body.scrollHeight))};
    });
    if (raster) {
      await q.setViewportSize({width: w, height: h});
      await q.goto('file://' + html);
      await q.evaluate(() => document.fonts.ready);
      await q.waitForTimeout(300);
      const jpg = (await q.screenshot({type: 'jpeg', quality: 82, fullPage: true})).toString('base64');
      await p.setContent(`<html><body style="margin:0;width:${w}px"><img src="data:image/jpeg;base64,${jpg}" style="display:block;width:${w}px;height:${h}px"></body></html>`);
      await p.waitForTimeout(200);
    }
    await p.setViewportSize({width: w, height: h});
    await p.pdf({path: pdf, width: w + 'px', height: (h + 1) + 'px', printBackground: true,
                 margin: {top: 0, right: 0, bottom: 0, left: 0}, pageRanges: '1'});
  }
  await b.close();
})();
