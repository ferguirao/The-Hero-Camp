"""Láminas de ilustraciones de línea, garabatos de contorno y logo.

Genera en ejemplos/fuente/: hoja-linea.html, ilustraciones-de-linea.html y logo.html.
Luego `node ejemplos/fuente/capturar.js` las pasa a PNG
(ilustraciones/_hoja-linea.png, ejemplos/ilustraciones-de-linea.png, ejemplos/logo.png).
"""
import re
import pathlib

M = pathlib.Path(__file__).resolve().parents[2]
F = M / 'ejemplos' / 'fuente'


def svg(ruta, clase='g'):
    s = (M / ruta).read_text()
    s = re.sub(r'<\?xml.*?\?>', '', s)
    s = re.sub(r'style="color:#003133;?"', '', s)
    s = re.sub(r'\swidth="[\d.]+" height="[\d.]+"', '', s, count=1)
    return s.replace('<svg', f'<svg class="{clase}"', 1)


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
h3{font-size:20px;font-weight:700;color:var(--thc-verde-oscuro);margin:40px 0 16px}
.g{display:block;width:100%%;height:100%%}
.g path{fill:currentColor}
.nota{font-size:13px;line-height:1.45;color:var(--thc-gris-oscuro)}
.nombre{font-size:14px;font-weight:600;color:var(--thc-verde-oscuro)}
code{font-size:12px;color:var(--thc-gris-oscuro)}
.ok,.no{display:inline-block;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;padding:2px 8px;border-radius:4px}
.ok{background:var(--thc-verde-claro);color:var(--thc-verde-oscuro)}
.no{background:var(--thc-rosa);color:#fff}
</style>%s</head><body>'''


def page(title, w, css, body):
    return HEAD % (title, w, css) + body + '</body></html>'


LINEA = [
    ('persona-saliendo-de-la-caja', 'Persona saliendo de la caja', 'Salir de la zona de confort, transformarse, celebrar un logro.',
     'Portada clara, cierre de programa'),
    ('sol', 'Sol', 'Energía, buen arranque, optimismo.', 'Portada sobre verde claro o blanco; marca de agua'),
    ('ovillo', 'Ovillo', 'Un lío por desenredar: complejidad, priorizar.', 'Separador lima, sangrando'),
    ('collar-de-bucles', 'Collar de bucles', 'Pasos, hitos, un calendario, iterar.', 'Separador rosa, sangrando'),
    ('rizo-con-flecha', 'Rizo con flecha', 'Empezamos aquí, bajar a tierra, siguiente paso.', 'Portada blanca, encima del kicker'),
]
CONTORNO = ['calavera', 'torbellino', 'ee-manuscrita', 'trebol', 'corona', 'rayo', 'flecha-sinuosa', 'corazon-doble', 'flecha-triple']

# ---------- Hoja de la librería: línea + contorno ----------
css_hoja = '''<style>
.rej{display:grid;gap:16px}
.rej.l{grid-template-columns:repeat(5,1fr)}
.rej.c{grid-template-columns:repeat(9,1fr)}
.t{background:var(--thc-gris-sutil);border-radius:8px;padding:16px;display:flex;flex-direction:column;align-items:center;gap:10px;color:var(--thc-verde-oscuro)}
.t .a{width:100%;aspect-ratio:1;display:flex;align-items:center;justify-content:center}
.t .a svg{max-width:100%;max-height:100%;width:auto;height:100%}
.t.c .a{width:80%}
.t code{color:var(--thc-verde-oscuro);font-size:12px;text-align:center}
</style>'''
b = '<div class="lamina-t">Librería · ilustraciones/linea y ilustraciones/contorno</div>'
b += '<div class="lamina-h"><b>Ilustraciones de línea</b> y garabatos de contorno</div>'
b += '<div class="rej l">' + ''.join(
    f'<div class="t"><div class="a">{svg(f"ilustraciones/linea/{n}.svg")}</div><code>linea/{n}</code></div>' for n, *_ in LINEA) + '</div>'
b += '<h3>Garabatos de contorno</h3><div class="rej c">' + ''.join(
    f'<div class="t c"><div class="a">{svg(f"ilustraciones/contorno/{n}.svg")}</div><code>{n}</code></div>' for n in CONTORNO) + '</div>'
(F / 'hoja-linea.html').write_text(page('Hoja de ilustraciones de línea', 1536, css_hoja, b))

# ---------- Lámina de uso de las ilustraciones de línea ----------
css_uso = '''<style>
.fila{display:grid;grid-template-columns:200px 1fr 1fr 330px;gap:20px;align-items:center;padding:20px 0;border-top:1px solid var(--thc-gris-claro)}
.ilu{background:var(--thc-gris-sutil);border-radius:8px;aspect-ratio:1;padding:18px;color:var(--thc-verde-oscuro)}
.fila img{width:100%;display:block;border-radius:6px;border:1px solid var(--thc-gris-claro)}
.fila .x{font-size:15px;line-height:1.45}
.fila .x b{color:var(--thc-verde-oscuro)}
.fila .x p{margin-bottom:6px}
.mock{position:relative;aspect-ratio:16/9;border-radius:6px;overflow:hidden}
.mock .pi{position:absolute}
.mock .pi svg{width:100%;height:auto}
.mock .ti{position:absolute;left:5%;bottom:9%;font-size:22px}
.mock .pr{position:absolute;right:8px;bottom:8px;font-size:10px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;background:#fff;color:var(--thc-verde-oscuro);padding:2px 6px;border-radius:3px}
.cab{display:grid;grid-template-columns:200px 1fr 1fr 330px;gap:20px;font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--thc-gris-oscuro)}
</style>'''
VO, LI, RO = 'var(--thc-verde-oscuro)', 'var(--thc-lima)', 'var(--thc-rosa)'
REF = {
    'persona-saliendo-de-la-caja': (('#fff', VO, VO, 'Sal de la caja', 'right:7%;bottom:8%;width:28%'),
                                    ('var(--thc-gris-sutil)', VO, VO, 'Tu primer<br>producto<br>con IA', 'right:5%;top:8%;width:40%'),
                                    'Blanco o gris sutil. A la derecha, ~25–35 % del ancho, con el título abajo a la izquierda; o grande (~40 %) junto a un titular a tres líneas.',
                                    'Su color, verde oscuro; nunca sobre foto ni sobre lima o rosa (las zonas blancas del dibujo se transparentan).'),
    'sol': (('var(--thc-verde-claro)', VO, VO, 'Arranca el programa', 'right:6%;top:8%;width:20%'),
            ('#fff', VO, VO, 'Arranca el programa', 'right:-20%;top:-35%;width:80%;opacity:.1'),
            'Verde claro o blanco. Pequeño arriba a la derecha (~20 % del ancho), o enorme y recortado como marca de agua (opacidad 10 %).',
            'Verde oscuro. Como marca de agua, verde oscuro al 10 %; nada encima salvo el título.'),
    'ovillo': ((LI, VO, VO, '4. Prioriza qué problema atacar', 'right:-6%;top:-14%;width:46%'),
               (VO, LI, '#fff', '4. Prioriza qué problema atacar', 'right:-6%;top:-14%;width:46%'),
               'Separador lima: grande (~40 % del ancho), sangrando por la esquina superior derecha; título abajo a la izquierda.',
               'Verde oscuro sobre lima. Sobre verde oscuro, lima.'),
    'collar-de-bucles': ((RO, '#fff', '#fff', '4. Calendario y metodología', 'right:4%;top:-12%;width:36%'),
                         (RO, VO, '#fff', '4. Calendario y metodología', 'right:4%;top:-12%;width:36%'),
                         'Separador rosa: grande, sangrando por arriba a la derecha; título abajo a la izquierda.',
                         'Blanco o verde oscuro sobre rosa.'),
    'rizo-con-flecha': (('#fff', LI, VO, 'Sesión estratégica', 'left:5%;top:48%;width:9%'),
                        (VO, LI, '#fff', 'Sesión estratégica', 'left:5%;top:48%;width:9%'),
                        'Portada blanca: pequeño (~8 % del ancho) justo encima del kicker, señalando el título.',
                        'Lima sobre blanco o verde oscuro (es decorativo, no lleva texto).'),
}
b = '<div class="lamina-t">Ilustraciones de línea · cómo se usan</div>'
b += '<div class="lamina-h">Una por pieza, <b>en portadas, separadores y cierres</b>. Nunca en una pieza de contenido.</div>'
b += '<div class="cab"><div>Ilustración</div><div>Uso principal</div><div>Variante</div><div>Regla</div></div>'


def mock(n, fondo, color, texto, titulo, pos):
    return (f'<div class="mock" style="background:{fondo};border:1px solid var(--thc-gris-claro)"><div class="pi" style="color:{color};{pos}">{svg(f"ilustraciones/linea/{n}.svg")}</div>'
            f'<div class="ti" style="color:{texto}">{titulo}</div></div>')
for n, nombre, idea, donde in LINEA:
    r1, r2, comp, color = REF[n]
    b += (f'<div class="fila"><div><div class="ilu">{svg(f"ilustraciones/linea/{n}.svg")}</div>'
          f'<div class="nombre" style="margin-top:8px">{nombre}</div><code>linea/{n}.svg</code></div>'
          + mock(n, *r1) + mock(n, *r2) +
          f'<div class="x"><p><b>Idea:</b> {idea}</p><p><b>Dónde:</b> {comp}</p><p><b>Color:</b> {color}</p></div></div>')
(F / 'ilustraciones-de-linea.html').write_text(page('Ilustraciones de línea', 1536, css_uso, b))

# ---------- Lámina del logo ----------
css_logo = '''<style>
svg.lg{width:100%;height:auto;display:block}
.vers{display:grid;grid-template-columns:1.1fr 1.6fr 2.2fr .8fr;gap:16px}
.v{background:var(--thc-gris-sutil);border-radius:8px;padding:24px;display:flex;flex-direction:column;justify-content:space-between;gap:14px;color:var(--thc-verde-oscuro);min-height:250px}
.v .a{flex:1;display:flex;align-items:center;justify-content:center}
.v .a svg{height:auto}
.fondos{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.f{border-radius:8px;height:200px;padding:20px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden}
.f .lg{width:96px}
.f .lg svg{width:100%;height:auto;display:block}
.f .et{font-size:13px;line-height:1.35}
.f .et b{display:block;font-size:14px}
.dos{display:grid;grid-template-columns:1fr 1fr;gap:32px}
.zona{background:var(--thc-gris-sutil);border-radius:8px;padding:28px;display:flex;gap:28px;align-items:center}
.caja{position:relative;padding:34px;outline:2px dashed var(--thc-rosa);outline-offset:0}
.caja svg{width:150px;height:auto;display:block;color:var(--thc-verde-oscuro)}
.cota{position:absolute;font-size:12px;font-weight:700;color:var(--thc-rosa)}
.tams{display:flex;gap:28px;align-items:flex-end;color:var(--thc-verde-oscuro)}
.tams div{display:flex;flex-direction:column;align-items:center;gap:6px}
.mal{display:grid;grid-template-columns:repeat(6,1fr);gap:16px}
.m{background:var(--thc-gris-sutil);border-radius:8px;padding:16px;display:flex;flex-direction:column;gap:10px}
.m .a{color:var(--thc-verde-oscuro);height:120px;display:flex;align-items:center;justify-content:center;border-radius:6px;overflow:hidden;position:relative}
.m .a svg{width:90px;height:auto}
.m .no{align-self:flex-start}
.m .x{font-size:13px;line-height:1.35}
ul.r{font-size:15px;line-height:1.5;padding-left:20px;color:var(--thc-negro)}
</style>'''
ap = 'logos/svg/logo-apilado-currentcolor.svg'
b = '<div class="lamina-t">Logo · logos/svg y logos/png</div>'
b += '<div class="lamina-h"><b>Siempre desde archivo.</b> Cuatro versiones, un color (o el bicolor) según el fondo.</div>'
b += '<h3 style="margin-top:0">Versiones</h3><div class="vers">'
for ruta, nombre, uso, ancho in [
    (ap, 'Apilado', 'Portadas, cierres, avatares, piezas grandes', 130),
    ('logos/svg/logo-simbolo-arriba-currentcolor.svg', 'Símbolo arriba', 'Portadas anchas, cabeceras de documento', 230),
    ('logos/svg/logo-horizontal-currentcolor.svg', 'Horizontal', 'Pies, cabeceras web, firmas de email', 340),
    ('logos/svg/simbolo-currentcolor.svg', 'Símbolo', 'Esquina de slides de una serie, favicon, perfil', 90)]:
    b += f'<div class="v"><div class="a"><div style="width:{ancho}px">{svg(ruta, "lg")}</div></div><div><div class="nombre">{nombre}</div><div class="nota">{uso}</div></div></div>'
b += '</div>'

b += '<h3>Color según el fondo</h3><div class="fondos">'
for fondo, texto, archivo, color, nombre, regla in [
    ('#FFFFFF;border:1px solid var(--thc-gris-claro)', 'var(--thc-negro)', 'logo-apilado-bicolor-claro.svg', None, 'Blanco · gris sutil', 'Bicolor claro (símbolo lima) o verde oscuro'),
    ('var(--thc-verde-claro)', 'var(--thc-negro)', ap, 'var(--thc-verde-oscuro)', 'Verde claro', 'Verde oscuro'),
    ('var(--thc-verde-oscuro)', '#fff', 'logo-apilado-bicolor-oscuro.svg', None, 'Verde oscuro', 'Bicolor oscuro (símbolo lima), lima o blanco'),
    ('var(--thc-lima)', 'var(--thc-verde-oscuro)', ap, 'var(--thc-verde-oscuro)', 'Lima', 'Verde oscuro'),
    ('var(--thc-rosa)', '#fff', ap, '#fff', 'Rosa', 'Blanco'),
    ('linear-gradient(rgba(0,49,51,.72),rgba(0,49,51,.72)),url(../../fotografia/documental-sala.jpg) center/cover', '#fff', ap, '#fff', 'Foto con velo', 'Blanco'),
    ('var(--thc-lima)', 'var(--thc-verde-oscuro)', 'simbolo-currentcolor.svg', 'rgba(0,49,51,.14)', 'Separador lima', 'Solo el símbolo, verde oscuro al 14 %, como marca de agua'),
    ('var(--thc-rosa)', '#fff', 'simbolo-currentcolor.svg', 'rgba(255,255,255,.14)', 'Separador rosa', 'Solo el símbolo, blanco al 14 %'),
]:
    ruta = archivo if archivo.startswith('logos') else f'logos/svg/{archivo}'
    estilo = f'color:{color}' if color else ''
    b += (f'<div class="f" style="background:{fondo}"><div class="lg" style="{estilo};align-self:flex-end">{svg(ruta, "lg")}</div>'
          f'<div class="et" style="color:{texto}"><b>{nombre}</b>{regla}</div></div>')
b += '</div>'

b += '<h3>Zona libre, tamaño y posición</h3><div class="dos"><div class="zona">'
b += f'<div class="caja"><span class="cota" style="top:10px;left:50%;transform:translateX(-50%)">½ S</span><span class="cota" style="left:8px;top:50%">½ S</span>{svg(ap, "lg")}</div>'
b += ('<ul class="r"><li><b>Zona libre:</b> media altura del símbolo (S) por cada lado. Ahí no entra texto, borde ni garabato.</li>'
      '<li><b>Posición:</b> arriba, a la izquierda o a la derecha; la misma en toda la serie. En una portada de 1920×1080, apilado de 192 px de ancho a 100 px de los bordes.</li>'
      '<li><b>Una vez por pieza.</b></li></ul></div>')
b += '<div class="zona"><div class="tams">'
for ruta, w, et in [(ap, 80, 'Apilado<br>mín. 80 px · 20 mm'), ('logos/svg/logo-horizontal-currentcolor.svg', 120, 'Horizontal<br>mín. 120 px · 30 mm'), ('logos/svg/simbolo-currentcolor.svg', 24, 'Símbolo<br>mín. 24 px · 8 mm')]:
    b += f'<div><div style="width:{w}px">{svg(ruta, "lg")}</div><span class="nota" style="text-align:center">{et}</span></div>'
b += '</div><ul class="r"><li>Por debajo de esos anchos, usa el símbolo.</li><li>Favicon y avatar: símbolo, nunca el apilado.</li></ul></div></div>'

b += '<h3>Usos incorrectos</h3><div class="mal">'
for estilo_a, estilo_svg, ruta, texto in [
    ('background:#fff', 'transform:scaleX(1.45)', ap, 'Deformar o cambiar proporciones'),
    ('background:#fff', 'transform:rotate(-14deg)', ap, 'Girarlo'),
    ('background:#fff', 'filter:drop-shadow(5px 5px 0 var(--thc-lima))', ap, 'Sombra, contorno o efectos'),
    ('background:#fff', 'color:#7a4fd6', ap, 'Colores fuera de la tabla (morado, amarillo, gris)'),
    ('background:var(--thc-lima)', 'color:#fff', ap, 'Poco contraste (blanco sobre lima, lima sobre blanco en el apilado entero)'),
    ('background:url(../../fotografia/documental-pizarra.jpg) center/cover', 'color:var(--thc-verde-oscuro)', ap, 'Sobre foto sin velo'),
]:
    b += f'<div class="m"><div class="a" style="{estilo_a}"><div style="{estilo_svg};width:90px">{svg(ruta, "lg")}</div></div><span class="no">No</span><div class="x">{texto}</div></div>'
b += '</div>'
(F / 'logo.html').write_text(page('Logo', 1536, css_logo, b))
print('ok')
