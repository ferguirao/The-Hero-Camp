"""Láminas de iconografía: ejemplos/fuente/iconografia.html y iconos/fuente-hoja.html.
Uso: python3 -I ejemplos/fuente/generar_iconos.py && node ejemplos/fuente/capturar.js
"""
import json, re, pathlib
M = pathlib.Path(__file__).resolve().parents[2]
F = M / 'ejemplos' / 'fuente'

def ico(name, peso='light', size=24, color='currentColor', extra=''):
    s = (M / 'iconos' / peso / f'{name}.svg').read_text()
    return s.replace('<svg', f'<svg width="{size}" height="{size}" style="color:{color};flex:none;{extra}"', 1)

def gar(name, w, color, extra=''):
    s = (M / 'ilustraciones' / f'{name}.svg').read_text()
    s = re.sub(r'<\?xml.*?\?>', '', s)
    s = re.sub(r'style="color:#003133;?"', '', s)
    return f'<span style="display:inline-block;width:{w}px;color:{color};{extra}">' + s.replace('<svg', '<svg class="g"', 1) + '</span>'

HEAD = '''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>%s</title>
<link rel="stylesheet" href="../../tokens/tokens.css">
<style>
@font-face{font-family:"DM Sans";src:url("../../fuentes/web/dm-sans-400.woff2");font-weight:400}
@font-face{font-family:"DM Sans";src:url("../../fuentes/web/dm-sans-600.woff2");font-weight:600}
@font-face{font-family:"DM Sans";src:url("../../fuentes/web/dm-sans-700.woff2");font-weight:700}
@font-face{font-family:"Permanent Marker";src:url("../../fuentes/web/permanent-marker-400.woff2")}
*{box-sizing:border-box;margin:0}
body{font-family:var(--fuente-principal);background:#fff;color:var(--thc-negro);width:%dpx;padding:48px}
.lamina-t{font-size:15px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--thc-gris-oscuro);margin-bottom:8px}
.lamina-h{font-size:34px;font-weight:400;color:var(--thc-verde-oscuro);letter-spacing:-.02em;margin-bottom:32px}
.lamina-h b{font-weight:700}
.sec{font-size:15px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--thc-verde-oscuro);margin:44px 0 16px}
.mk{font-family:var(--fuente-acento);text-transform:uppercase}
.g{display:block;width:100%%;height:auto}.g path,.g *{fill:currentColor}
.nota{font-size:13px;line-height:1.4;color:var(--thc-gris-oscuro);margin-top:8px}
%s
</style></head><body>'''

# ---------- Hoja del subconjunto ----------
idx = json.loads((M / 'iconos' / 'indice.json').read_text())
grupos = ''
for g in idx['grupos']:
    celdas = ''.join(f'<div class="cel">{ico(i["nombre"], size=32, color="var(--thc-verde-oscuro)")}<span>{i["nombre"]}</span><em>{i["phosphor"]}</em></div>' for i in g['iconos'])
    grupos += f'<div class="sec">{g["grupo"]}</div><div class="rej">{celdas}</div>'
css_h = '.rej{display:grid;grid-template-columns:repeat(8,1fr);padding:1px 0 0 1px}.cel{background:var(--thc-gris-sutil);border:1px solid var(--thc-gris-claro);margin:-1px 0 0 -1px;display:flex;flex-direction:column;align-items:center;gap:8px;padding:20px 6px 14px}.cel span{font-size:13px;color:var(--thc-verde-oscuro)}.cel em{font-style:normal;font-size:11px;color:var(--thc-gris-oscuro)}.sec{margin-top:32px}'
(M / 'iconos' / 'fuente-hoja.html').write_text(HEAD.replace('../../', '../') % ('Iconos THC', 1200, css_h) +
    f'<div class="lamina-t">Iconografía · subconjunto de marca</div><div class="lamina-h"><b>Phosphor light</b> · {sum(len(g["iconos"]) for g in idx["grupos"])} iconos en iconos/light e iconos/regular (nombre THC / nombre Phosphor)</div>{grupos}</body></html>')

# ---------- Lámina de uso ----------
# 1. Tamaños y peso
tam = ''
for px, peso in [(16, 'regular'), (20, 'regular'), (24, 'light'), (32, 'light'), (48, 'light')]:
    trazo = (16 if peso == 'regular' else 12) * px / 256
    tam += f'<div class="tm"><div class="tmi">{ico("calendario", peso, px, "var(--thc-verde-oscuro)")}</div><b>{px} px</b><span>{peso} · trazo {trazo:.2f} px</span></div>'

# 2. Color por fondo
fondos = [
    ('Blanco', '#FFFFFF', 'var(--thc-verde-oscuro)', 'var(--thc-negro)', 'var(--thc-gris-oscuro)'),
    ('Gris sutil', '#F4F6F5', 'var(--thc-verde-oscuro)', 'var(--thc-negro)', 'var(--thc-gris-oscuro)'),
    ('Verde claro', '#EAFFBF', 'var(--thc-verde-oscuro)', 'var(--thc-negro)', 'var(--thc-gris-oscuro)'),
    ('Verde oscuro', '#003133', '#FFFFFF', '#FFFFFF', 'var(--thc-gris-medio)'),
    ('Lima', '#98DA01', 'var(--thc-verde-oscuro)', 'var(--thc-verde-oscuro)', 'var(--thc-verde-oscuro)'),
    ('Rosa', '#E83B83', '#FFFFFF', '#FFFFFF', '#FFFFFF'),
]
cf = ''
for n, bg, ic, tx, ap in fondos:
    filas = ''.join(f'<div class="fila" style="color:{tx}">{ico(i, size=24, color=ic)}<span>{t}</span></div>' for i, t in [('duracion', '12 semanas'), ('sesion-online', 'Online en directo'), ('certificado', 'Certificado')])
    cf += f'<div class="fc" style="background:{bg}"><div class="fn" style="color:{ap}">{n.upper()}</div>{filas}</div>'

# 3. Icono o garabato
iog = f'''<div class="dos">
<div class="caja"><div class="lbl">Icono: función. Dato que se lee</div>
 <div style="display:flex;gap:28px;flex-wrap:wrap;margin-top:18px">
 {''.join(f'<div class="fila">{ico(i, size=24, color="var(--thc-verde-oscuro)")}<span>{t}</span></div>' for i, t in [('calendario', '15 de enero'), ('duracion', '4 h por sesión'), ('ubicacion', 'Madrid u online'), ('grupo', '20 plazas')])}
 </div>
 <a class="btn">Reservar plaza {ico("flecha-derecha", "regular", 20, "var(--thc-verde-oscuro)")}</a></div>
<div class="caja"><div class="lbl">Garabato: emoción. Énfasis que se siente</div>
 <div style="position:relative;margin-top:14px">
 <div style="font-size:36px;font-weight:600;color:var(--thc-verde-oscuro);letter-spacing:-.02em;line-height:1.1">Del curso<br>al impacto</div>
 {gar("flecha-con-rizo", 70, "var(--thc-lima)", "position:absolute;left:250px;top:-10px;transform:rotate(30deg)")}
 {gar("chispas-tres", 56, "var(--thc-rosa)", "position:absolute;left:330px;top:40px")}
 </div><div class="nota" style="margin-top:56px">Sin icono. Si quieres sumar personalidad, es un garabato.</div></div>
</div>'''

# 4. Sí y no
def par(si, no, cap_si, cap_no):
    return f'<div class="par"><div class="ej"><span class="tag si">SÍ</span><div class="lienzo">{si}</div><div class="nota">{cap_si}</div></div><div class="ej"><span class="tag no">NO</span><div class="lienzo">{no}</div><div class="nota">{cap_no}</div></div></div>'
V = 'var(--thc-verde-oscuro)'
lista = lambda items, col=V, peso='light', extra='': ''.join(f'<div class="fila">{ico(i, peso, 24, col, extra)}<span>{t}</span></div>' for i, t in items)
pares = ''.join([
    par(lista([('check', 'Mentoría 1:1'), ('check', 'Casos reales'), ('check', 'Comunidad')]),
        '<div class="fila"><span style="font-size:20px">✅</span><span>Mentoría 1:1</span></div><div class="fila"><span class="material">' + ico('check-circulo', 'regular', 24, V) + '</span><span>Casos reales</span></div><div class="fila"><span style="font-size:20px">🚀</span><span>Comunidad</span></div>',
        'Una librería, un peso, un color.', 'Emojis, pesos y estilos mezclados.'),
    par(lista([('objetivo', 'Objetivos'), ('crecimiento', 'Métricas'), ('hoja-de-ruta', 'Roadmap')]),
        ''.join(f'<div class="fila"><span style="background:{c};border-radius:50%;width:40px;height:40px;display:flex;align-items:center;justify-content:center">{ico(i, size=22, color="#fff")}</span><span>{t}</span></div>' for i, t, c in [('objetivo', 'Objetivos', 'var(--thc-lima)'), ('crecimiento', 'Métricas', 'var(--thc-rosa)'), ('hoja-de-ruta', 'Roadmap', 'var(--thc-amarillo)')]),
        'El icono va suelto, al tamaño del texto.', 'Sin círculos ni cuadrados de color detrás.'),
    par('<div style="font-size:30px;font-weight:600;color:var(--thc-verde-oscuro);line-height:1.1">Producto con IA</div>' + gar('chispas-cuatro', 64, 'var(--thc-lima)', 'margin-top:10px'),
        '<div style="display:flex;align-items:center;gap:14px"><div style="font-size:30px;font-weight:600;color:var(--thc-verde-oscuro);line-height:1.1">Producto con IA</div>' + ico('ia', 'light', 96, 'var(--thc-lima)') + '</div>',
        'La decoración y el énfasis los pone un garabato.', 'Un icono gigante como ilustración.'),
    par(lista([('email', 'Escríbenos'), ('telefono', 'Llámanos')], V),
        lista([('email', 'Escríbenos'), ('telefono', 'Llámanos')], 'var(--thc-lima)'),
        'Color del texto que acompaña.', 'Lima sobre blanco: no se lee y no es una acción.'),
])

css_l = '''.tms{display:flex;gap:40px;align-items:flex-end}.tm{display:flex;flex-direction:column;gap:6px;font-size:14px;color:var(--thc-gris-oscuro)}.tm b{color:var(--thc-verde-oscuro)}.tmi{height:56px;display:flex;align-items:flex-end}
.fcs{display:grid;grid-template-columns:repeat(6,1fr);gap:14px}.fc{padding:20px 18px;border:1px solid var(--thc-gris-claro)}.fn{font-size:12px;font-weight:600;letter-spacing:.06em;margin-bottom:12px}
.fila{display:flex;align-items:center;gap:10px;font-size:16px;line-height:1.5;margin:6px 0}
.dos{display:grid;grid-template-columns:1fr 1fr;gap:24px}.caja{border:1px solid var(--thc-gris-claro);padding:26px;min-height:210px}.lbl{font-weight:600;color:var(--thc-verde-oscuro)}
.btn{display:inline-flex;align-items:center;gap:10px;margin-top:22px;background:var(--thc-lima);color:var(--thc-verde-oscuro);font-weight:700;font-size:16px;padding:12px 22px;border-radius:999px}
.pares{display:grid;grid-template-columns:1fr 1fr;gap:28px 40px}.par{display:grid;grid-template-columns:1fr 1fr;gap:14px}.ej{position:relative}.lienzo{border:1px solid var(--thc-gris-claro);padding:24px 20px;min-height:170px}
.tag{position:absolute;top:-10px;left:-10px;z-index:2;font-weight:700;font-size:13px;padding:3px 10px;color:#fff}.no{background:var(--thc-rosa)}.si{background:var(--thc-verde-oscuro)}'''
(F / 'iconografia.html').write_text(HEAD % ('Iconografía', 1440, css_l) + f'''
<div class="lamina-t">Iconografía · cómo se usa</div>
<div class="lamina-h"><b>Phosphor light</b>: los iconos hacen que funcione, los garabatos hacen que emocione</div>
<div class="sec">1 · Tamaño y peso</div><div class="tms">{tam}</div>
<div class="nota">Light de 24 px en adelante; por debajo, regular, para que el trazo no baje de 1 px. El icono mide lo que la línea de texto que acompaña.</div>
<div class="sec">2 · Color por fondo</div><div class="fcs">{cf}</div>
<div class="nota">El icono toma el color del titular de ese fondo. Lima solo cuando el icono es la acción (o el botón).</div>
<div class="sec">3 · ¿Icono o garabato?</div>{iog}
<div class="sec">4 · Sí y no</div><div class="pares">{pares}</div>
</body></html>''')
print('ok')
