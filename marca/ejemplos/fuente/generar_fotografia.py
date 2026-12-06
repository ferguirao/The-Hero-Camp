"""Láminas de fotografía: tratamiento y encuadre, y layouts por formato.
Escribe ejemplos/fuente/fotografia-tratamiento.html y fotografia-layouts.html.
Cada pieza se maqueta a su tamaño real (1920 x 1080, 1080 x 1350...) con los
tamaños de 05-formatos-y-layouts.md y se reduce con transform: scale().
Uso: python3 -I ejemplos/fuente/generar_fotografia.py  (y luego capturar.js)"""
import re, pathlib
M = pathlib.Path(__file__).resolve().parents[2]
F = M / 'ejemplos' / 'fuente'
FOTO = '../../fotografia/'


def svg(name, color, style=''):
    s = (M / 'ilustraciones' / f'{name}.svg').read_text()
    s = re.sub(r'<\?xml.*?\?>', '', s)
    s = re.sub(r'style="color:#003133;?"', '', s)
    s = re.sub(r'\swidth="[\d.]+"\sheight="[\d.]+"', '', s, count=1)
    return f'<div class="gb" style="color:{color};{style}">{s}</div>'


def logo(kind, color, style):
    s = (M / 'logos' / 'svg' / f'{kind}-currentcolor.svg').read_text()
    return f'<div class="lg" style="color:{color};{style}">{s}</div>'


HEAD = '''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>%s</title>
<link rel="stylesheet" href="../../tokens/tokens.css">
<style>
@font-face{font-family:"DM Sans";src:url("../../fuentes/web/dm-sans-400.woff2");font-weight:400}
@font-face{font-family:"DM Sans";src:url("../../fuentes/web/dm-sans-500.woff2");font-weight:500}
@font-face{font-family:"DM Sans";src:url("../../fuentes/web/dm-sans-600.woff2");font-weight:600}
@font-face{font-family:"DM Sans";src:url("../../fuentes/web/dm-sans-700.woff2");font-weight:700}
@font-face{font-family:"Permanent Marker";src:url("../../fuentes/web/permanent-marker-400.woff2")}
*{box-sizing:border-box;margin:0}
body{font-family:var(--fuente-principal);background:#fff;color:var(--thc-negro);width:1440px;padding:48px}
.lamina-t{font-size:15px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--thc-gris-oscuro);margin-bottom:8px}
.lamina-h{font-size:34px;font-weight:400;color:var(--thc-verde-oscuro);letter-spacing:-.02em;margin-bottom:32px}
.lamina-h b{font-weight:700}
h3.sec{font-size:15px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--thc-gris-oscuro);margin:44px 0 16px}
h3.sec span{font-weight:400;text-transform:none;letter-spacing:0;margin-left:10px}
.mk{font-family:var(--fuente-acento);text-transform:uppercase;font-weight:400}
.gb{position:absolute;line-height:0}.gb svg{width:100%%;height:auto;display:block}.gb svg *{fill:currentColor}
.lg{position:absolute;line-height:0}.lg svg{width:100%%;height:auto;display:block}
.fila{display:flex;gap:24px;align-items:flex-start;flex-wrap:wrap}
.item{flex:none}
.marco{position:relative;overflow:hidden;outline:1px solid var(--thc-gris-claro)}
.lienzo{position:absolute;left:0;top:0;transform-origin:0 0;overflow:hidden}
.cap{margin-top:12px;font-size:14px;line-height:1.4}
.cap b{display:block;font-size:15px;color:var(--thc-verde-oscuro);margin-bottom:2px}
.cap i{font-style:normal;color:var(--thc-gris-oscuro);font-size:12.5px;display:block;margin-top:4px}
.ph{position:absolute;display:block;object-fit:cover}
.bn{filter:grayscale(1) contrast(1.1)}
.calida{filter:sepia(.12) saturate(1.05) contrast(1.02)}
.velo{position:absolute;inset:0;background:var(--thc-verde-oscuro);opacity:.78}
.no-tag{position:absolute;top:10px;right:10px;background:var(--thc-rosa);color:#fff;font-weight:700;font-size:13px;padding:4px 8px;z-index:5}
.si-tag{position:absolute;top:10px;right:10px;background:var(--thc-lima);color:var(--thc-verde-oscuro);font-weight:700;font-size:13px;padding:4px 8px;z-index:5}
.nota{font-size:13px;line-height:1.45;color:var(--thc-gris-oscuro);margin-top:32px}
.nota b{color:var(--thc-negro)}
%s
</style></head><body>'''


def page(title, css, body):
    return HEAD % (title, css) + body + '</body></html>'


def pieza(w, h, ancho, inner, titulo, texto, medida, extra=''):
    """Pieza de w x h px reales mostrada a `ancho` px."""
    s = ancho / w
    alto = round(h * s)
    return (f'<div class="item" style="width:{ancho}px"><div class="marco" style="width:{ancho}px;height:{alto}px">'
            f'<div class="lienzo" style="width:{w}px;height:{h}px;transform:scale({s:.5f})">{inner}</div>{extra}</div>'
            f'<div class="cap"><b>{titulo}</b>{texto}<i>{medida}</i></div></div>')


def img(src, x, y, w, h, cls='', pos='50% 50%', style=''):
    return (f'<img src="{FOTO}{src}" class="ph {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;'
            f'object-position:{pos};{style}">')


def txt(x, y, w, html, style):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;{style}">{html}</div>'


def bottom(x, b, w, html, style):
    return f'<div style="position:absolute;left:{x}px;bottom:{b}px;width:{w}px;{style}">{html}</div>'


VO = 'var(--thc-verde-oscuro)'
LI = 'var(--thc-lima)'
VC = 'var(--thc-verde-claro)'
RO = 'var(--thc-rosa)'
BL = '#fff'
H1S = 'font-size:96px;font-weight:600;line-height:1.05;letter-spacing:-.02em'      # slide
H2S = 'font-size:72px;font-weight:600;line-height:1.08;letter-spacing:-.02em'
BS = 'font-size:32px;line-height:1.45'
H6S = 'font-size:28px;font-weight:600;letter-spacing:.06em;text-transform:uppercase'
H1R = 'font-size:108px;font-weight:700;line-height:1.02;letter-spacing:-.02em'     # redes
BR = 'font-size:36px;line-height:1.4'

# =========================== Lámina 1: tratamiento y encuadre ===========================
W, H = 1200, 900  # piezas 4:3 de muestra
A = 432

trat = [
    pieza(W, H, A, img('documental-sala.jpg', 0, 0, W, H, 'calida'),
          '1 · Color natural, algo cálido', 'Por defecto cuando la foto va limpia, al lado del texto. Corrige blancos y sube la temperatura un punto; nada de saturar.',
          'Documental y bodegón sin intervenir'),
    pieza(W, H, A, img('documental-sala.jpg', 0, 0, W, H, 'bn'),
          '2 · Blanco y negro', 'Siempre que la foto lleve algo encima (velo, garabato, marco, caja). Desaturada al 100 % y con un punto más de contraste.',
          'Retratos, bodegones intervenidos, fondos'),
    pieza(W, H, A, img('documental-sala.jpg', 0, 0, W, H, 'bn') + '<div class="velo"></div>'
          + bottom(80, 80, 900, '<div class="mk" style="color:var(--thc-lima);font-size:48px;margin-bottom:12px">Bloque 2</div>'
                   '<div style="font-size:84px;font-weight:600;line-height:1.05;letter-spacing:-.02em;color:#fff">Prioriza qué problema atacar</div>', ''),
          '3 · B/N con velo verde oscuro', 'Para poner texto encima. Velo de verde oscuro al 78 % (70–85 %), en modo normal. Texto en blanco y acento en lima.',
          'Portadas, separadores, mensajes, stories'),
    pieza(W, H, A, img('bodegon-portatil.jpg', 0, 0, W, H, 'bn')
          + svg('espiral-grande', LI, 'left:520px;top:120px;width:200px')
          + bottom(70, 90, 1060, '<span class="mk" style="background:var(--thc-lima);color:var(--thc-verde-oscuro);font-size:64px;padding:12px 28px;display:inline-block">El café de antes de lanzar</span>', ''),
          '4 · B/N con caja de color', 'Cuando no quieres velo: el texto va en una caja lima (o verde oscuro) apoyada en una zona lisa de la foto, y un garabato en lima.',
          'Redes, piezas de campaña'),
    pieza(W, H, A, f'<div style="position:absolute;inset:0;background:{LI}"></div>'
          + svg('bucles-grandes', VO, 'left:640px;top:70px;width:470px;opacity:1')
          + img('retrato-silueta.png', 330, 60, 660, 840, 'bn', 'center bottom', 'object-fit:contain')
          + svg('chispas-tres', VO, 'left:250px;top:150px;width:120px'),
          '5 · Silueta recortada', 'La persona sin fondo, en B/N, sobre un color plano de marca. Detrás, garabatos que asoman; nunca sobre la cara.',
          'Portadas de carrusel, ponentes, campañas'),
    pieza(W, H, A, f'<div style="position:absolute;inset:0;background:{VC}"></div>'
          + '<div style="position:absolute;left:330px;top:130px;width:540px;height:540px;border-radius:50%;overflow:hidden">'
          + img('retrato-brazos-cruzados.jpg', -130, -20, 840, 560, 'bn', '70% 30%') + '</div>'
          + svg('destello-cuatro-puntas', VO, 'left:860px;top:110px;width:110px'),
          '6 · Recorte en círculo', 'Retratos de rejilla (equipo, profesores). Cara centrada, de hombros arriba, todas a la misma escala. Fondo de marca detrás.',
          'Web, firmas, listados de personas'),
]

# Encuadre
lineas = ('<svg viewBox="0 0 1200 900" style="position:absolute;inset:0;width:100%;height:100%">'
          '<g stroke="#fff" stroke-width="3" stroke-dasharray="14 10" opacity=".9">'
          '<line x1="400" y1="0" x2="400" y2="900"/><line x1="800" y1="0" x2="800" y2="900"/>'
          '<line x1="0" y1="300" x2="1200" y2="300"/><line x1="0" y1="600" x2="1200" y2="600"/></g></svg>')
encuadre = [
    pieza(W, H, A, img('retrato-brazos-cruzados.jpg', 0, 0, W, H, '', '50% 30%') + lineas
          + f'<div style="position:absolute;left:40px;top:40px;width:330px;height:820px;border:6px dashed {LI};background:rgba(152,218,1,.12)"></div>'
          + txt(60, 380, 290, 'Zona para el texto', f'font-size:44px;font-weight:700;color:{LI};line-height:1.1'),
          'Tercios y mirada hacia dentro', 'Ojos en el tercio superior, aire sobre la cabeza. La persona mira o se gira hacia el lado donde irá el texto, no hacia fuera de la pieza.',
          'Retratos y documental', '<span class="si-tag">SÍ</span>'),
    pieza(W, H, A, img('retrato-brazos-cruzados.jpg', 0, 0, W, H, '', '50% 30%')
          + '<svg viewBox="0 0 1200 900" style="position:absolute;inset:0;width:100%;height:100%"><g fill="none" stroke-width="8">'
          '<line x1="0" y1="392" x2="1200" y2="392" stroke="#E83B83" stroke-dasharray="30 18"/>'
          '<line x1="0" y1="560" x2="1200" y2="560" stroke="#98DA01"/><line x1="0" y1="800" x2="1200" y2="800" stroke="#98DA01"/></g></svg>'
          + txt(40, 330, 360, '<span style="background:#E83B83;color:#fff;padding:4px 12px">Cuello: no</span>', 'font-size:36px;font-weight:700')
          + txt(40, 498, 360, '<span style="background:#003133;color:#fff;padding:4px 12px">Pecho: sí</span>', 'font-size:36px;font-weight:700')
          + txt(40, 738, 360, '<span style="background:#003133;color:#fff;padding:4px 12px">Cintura: sí</span>', 'font-size:36px;font-weight:700'),
          'Recorta por articulaciones', 'Los cortes van entre articulaciones: pecho, cintura, medio muslo. Un corte en el cuello, la muñeca o la rodilla deja a la persona “amputada”.',
          'Cualquier foto con personas'),
    pieza(W, H, A, '<div style="position:absolute;inset:0;background:var(--thc-gris-sutil)"></div>'
          + ''.join(
              f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden;outline:4px solid #003133">'
              + img('retrato-brazos-cruzados.jpg', 0, 0, w, h, '', pos) + '</div>'
              + txt(x, y + h + 16, 400, lab, 'font-size:34px;font-weight:700;color:#003133')
              for x, y, w, h, pos, lab in [(50, 120, 520, 292, '50% 35%', '16:9'), (620, 120, 220, 275, '62% 20%', '4:5'),
                                           (890, 120, 260, 260, '62% 15%', '1:1'), (50, 520, 520, 260, '55% 25%', '2:1')]),
          'Un punto focal, varios recortes', 'Antes de recortar, decide el punto focal (la cara, la mano que escribe) y mantenlo en el tercio superior en todos los formatos de la serie.',
          'Al adaptar una foto a slide, post, story y email', '<span class="si-tag">SÍ</span>'),
]

no_mas = [
    pieza(W, H, A, f'<div style="position:absolute;inset:0;background:var(--thc-gris-sutil)"></div>'
          + img('documental-pizarra.jpg', 150, 110, 900, 680, '', '50% 30%', 'border-radius:60px;box-shadow:0 30px 60px rgba(0,0,0,.35)'),
          'Esquinas redondeadas y sombra difusa', 'En el registro expresivo la foto es recta, con borde de 2 px y sombra sólida; en el editorial, recta o con el radio editorial. Nunca sombra difuminada.',
          '', '<span class="no-tag">NO</span>'),
    pieza(W, H, A, img('retrato-brazos-cruzados.jpg', 0, 0, W, H, '', '50% 50%', 'object-fit:fill'),
          'Foto deformada', 'Nunca se estira para llenar un hueco: se recorta (object-fit: cover) y se elige el punto focal.',
          '', '<span class="no-tag">NO</span>'),
    pieza(W, H, A, img('documental-sala.jpg', 0, 0, 400, H, 'calida', '30% 50%')
          + img('documental-pizarra.jpg', 400, 0, 400, H, 'bn', '50% 30%')
          + img('bodegon-portatil.jpg', 800, 0, 400, H, '', '50% 50%', 'filter:sepia(.7) saturate(2) hue-rotate(-20deg)'),
          'Mezclar tratamientos en una serie', 'Una rejilla, un carrusel o un deck lleva un solo tratamiento: o todo color natural, o todo B/N. Ni una foto virada.',
          '', '<span class="no-tag">NO</span>'),
]

body1 = ('<div class="lamina-t">Fotografía · tratamiento y encuadre</div>'
         '<div class="lamina-h">Color natural si la foto va limpia; <b>B/N si lleva algo encima</b>. El único velo es verde oscuro.</div>'
         '<h3 class="sec">Tratamientos<span>de menos a más intervenido</span></h3>'
         '<div class="fila">' + ''.join(trat) + '</div>'
         '<h3 class="sec">Encuadre</h3><div class="fila">' + ''.join(encuadre) + '</div>'
         '<h3 class="sec">Lo que no se hace<span>además de lo de imagenes-en-composicion.png</span></h3><div class="fila">' + ''.join(no_mas) + '</div>'
         '<div class="nota">Fotos de ejemplo: <b>fotografia/</b> (solo ilustran; licencia sin documentar). '
         'La silueta de <b>retrato-silueta.png</b> está recortada de <b>retrato-brazos-cruzados.jpg</b>. Reglas: <b>guia/09-fotografia.md</b>.</div>')

(F / 'fotografia-tratamiento.html').write_text(page('Fotografía: tratamiento y encuadre', '', body1))

# =========================== Lámina 2: layouts por formato ===========================
SW, SH = 1920, 1080
SA = 432
logo_s = lambda c: logo('simbolo', c, 'right:120px;top:96px;width:84px')

slides = [
    pieza(SW, SH, SA, img('documental-sala.jpg', 0, 0, SW, SH, 'bn') + '<div class="velo"></div>' + logo_s(LI)
          + bottom(120, 96, 1300, f'<div class="mk" style="color:{LI};font-size:48px;margin-bottom:24px">Bloque 2</div>'
                   f'<div style="{H1S};color:#fff">Prioriza qué problema atacar</div>', ''),
          'S1 · A sangre con velo', 'Portada, separador o mensaje. Texto abajo a la izquierda, en los márgenes de la slide.',
          'Foto 1920 × 1080 (16:9) · B/N + velo 78 %'),
    pieza(SW, SH, SA, img('documental-pizarra.jpg', 960, 0, 960, SH, 'calida', '50% 30%')
          + txt(120, 300, 720, f'<div style="{H6S};color:var(--thc-gris-oscuro);margin-bottom:28px">Método</div>'
                f'<div style="{H2S};color:{VO};margin-bottom:32px">Aprender haciendo, con casos reales</div>'
                f'<div style="{BS}">Cada semana resuelves un problema de producto de una empresa real.</div>', ''),
          'S2 · Mitad foto, mitad texto', 'Contenido que la foto prueba. La foto sangra por arriba, abajo y su lado; el texto respeta el margen.',
          'Foto 960 × 1080 (8:9) · color natural'),
    pieza(SW, SH, SA, img('documental-pantalla.jpg', 0, 0, 640, SH, 'calida', '40% 50%')
          + txt(760, 120, 1040, f'<div style="{H6S};color:var(--thc-gris-oscuro);margin-bottom:28px">Caso</div>'
                f'<div style="{H2S};color:{VO};margin-bottom:40px">Tres señales de que el discovery no está funcionando</div>'
                f'<div style="{BS}">1. Las ideas llegan ya decididas.<br>2. Nadie habla con usuarios desde hace un mes.<br>3. El roadmap no cambia nunca.</div>', ''),
          'S3 · Tercio de foto', 'Cuando el texto necesita sitio (listas, pasos). La foto es apoyo, no protagonista.',
          'Foto 640 × 1080 (16:27, ~3:5) · color natural'),
    pieza(SW, SH, SA, f'<div style="position:absolute;inset:0;background:{VO}"></div>'
          + svg('bucles-grandes', LI, 'left:1060px;top:90px;width:760px')
          + img('retrato-silueta.png', 1000, 140, 760, 940, 'bn', 'center bottom', 'object-fit:contain')
          + svg('rayo-relleno', 'var(--thc-amarillo)', 'left:960px;top:230px;width:110px')
          + txt(120, 330, 820, f'<div style="font-size:36px;font-weight:600;color:#fff;margin-bottom:24px">Nos acompañará</div>'
                f'<div class="mk" style="color:{LI};font-size:104px;line-height:1.02;margin-bottom:28px">Fulanito de Tal</div>'
                f'<div style="{H6S};color:var(--thc-gris-medio)">Head of Product · Empresa</div>', ''),
          'S4 · Silueta recortada con garabatos', 'Ponente o invitado con más energía que el retrato con marco. La silueta apoya en el borde inferior; garabatos detrás.',
          'Silueta ~760 × 940 · B/N sobre verde oscuro'),
    pieza(SW, SH, SA, img('documental-sala.jpg', 0, 0, 1120, SH, 'calida')
          + img('documental-pizarra.jpg', 1152, 0, 768, 524, 'calida', '50% 25%')
          + img('bodegon-portatil.jpg', 1152, 556, 768, 524, 'calida')
          + bottom(0, 0, 1120, f'<div style="background:#fff;padding:40px 64px 40px 120px;display:inline-block"><div style="{H2S};color:{VO}">Así es una semana en el bootcamp</div></div>', ''),
          'S5 · Mosaico 1 + 2', 'Para contar un ambiente o un evento. Una foto manda (≥ 55 % del ancho) y dos acompañan. Medianil de 32 px, mismo tratamiento.',
          '1120 × 1080 + 2 × (768 × 524) · medianil 32'),
    pieza(SW, SH, SA, img('bodegon-portatil.jpg', 0, 0, SW, SH, 'calida'),
          'S6 · Pausa a sangre', 'Descanso o cambio de ritmo: la foto sola, sin texto ni logo. Color natural. Como mucho una por bloque.',
          'Foto 1920 × 1080 (16:9) · ≥ 2400 px de origen'),
]

# Web
web = [
    pieza(1440, 720, 660, f'<div style="position:absolute;inset:0;background:#fff"></div>'
          + txt(64, 170, 600, f'<div class="mk" style="color:{RO};font-size:26px;margin-bottom:16px">Nueva edición</div>'
                f'<div style="font-size:64px;font-weight:700;line-height:1.05;letter-spacing:-.02em;color:{VO};margin-bottom:24px">Conviértete en Product Manager</div>'
                f'<div style="font-size:20px;line-height:1.5;margin-bottom:32px">16 semanas, en directo, con casos reales y una comunidad que te abre puertas.</div>'
                f'<span style="display:inline-block;background:{LI};color:{VO};font-weight:700;font-size:18px;padding:16px 28px;border:2px solid {VO};box-shadow:4px 4px 0 {VO}">Quiero apuntarme</span>', '')
          + f'<div style="position:absolute;left:800px;top:80px;width:448px;height:560px;border:2px solid {VO};box-shadow:8px 8px 0 {VO};overflow:hidden">'
          + img('documental-pizarra.jpg', 0, 0, 448, 560, 'calida', '50% 30%') + '</div>'
          + svg('chispa-con-rayitas', LI, 'left:1210px;top:40px;width:120px'),
          'W1 · Hero partido', 'Texto a la izquierda, foto a la derecha con el borde y la sombra del registro expresivo. Un garabato que sale del marco.',
          'Foto 4:5 (≥ 800 × 1000) · en móvil pasa arriba a 4:3'),
    pieza(1440, 617, 660, img('documental-sala.jpg', 0, 0, 1440, 617, 'bn') + '<div class="velo"></div>'
          + txt(64, 230, 1100, f'<div style="font-size:56px;font-weight:600;line-height:1.1;letter-spacing:-.02em;color:#fff">Más de 3.000 profesionales ya han pasado por <span style="color:{LI}">The Hero Camp</span></div>', ''),
          'W2 · Banda a sangre con velo', 'Rompe una página larga entre secciones. Una frase, sin botón o con uno.',
          'Banda 21:9 (2560 × 1097 de origen) · B/N + velo'),
]

tarj = ''.join(
    f'<div style="position:absolute;left:{64 + i * 448}px;top:64px;width:416px;border:2px solid {VO};box-shadow:5px 5px 0 {VO};background:#fff">'
    f'<div style="position:relative;height:260px;border-bottom:2px solid {VO}">{img(f, 0, 0, 412, 260, "calida", p)}</div>'
    f'<div style="padding:24px"><div style="font-size:22px;font-weight:600;color:{VO};margin-bottom:6px">{t}</div><div style="font-size:16px">{d}</div></div></div>'
    for i, (f, p, t, d) in enumerate([('documental-pantalla.jpg', '40% 50%', 'Product Discovery', '8 semanas · online'),
                                       ('documental-pizarra.jpg', '50% 25%', 'Product Leadership', '10 semanas · Madrid'),
                                       ('bodegon-portatil.jpg', '50% 50%', 'AI for Product', '6 semanas · online')]))
equipo = ''.join(
    f'<div style="position:absolute;left:{64 + i * 270}px;top:70px;width:230px;text-align:left">'
    f'<div style="width:230px;height:230px;background:{bg};display:grid;place-items:center"><img src="{FOTO}retrato-recortado-{n}.png" style="width:86%;display:block"></div>'
    f'<div style="font-size:20px;font-weight:600;color:{VO};margin-top:14px">Nombre Apellido</div><div style="font-size:16px;color:var(--thc-gris-oscuro)">Profesor/a</div></div>'
    for i, (n, bg) in enumerate([(1, VC), (2, VC), (3, VC), (1, VC), (2, VC)]))
email = (f'<div style="position:absolute;inset:0;background:var(--thc-gris-sutil)"></div>'
         f'<div style="position:absolute;left:0;top:0;width:600px;height:300px;overflow:hidden">'
         + img('bodegon-portatil.jpg', 0, 0, 600, 300, 'bn') + '<div class="velo"></div>'
         + logo('simbolo', LI, 'left:32px;top:28px;width:40px')
         + bottom(32, 32, 520, f'<div style="font-size:34px;font-weight:700;line-height:1.1;color:#fff">Tu plaza en Product Discovery está <span style="color:{LI}">confirmada</span></div>', '')
         + '</div>')

web2 = [
    pieza(1440, 520, 584, f'<div style="position:absolute;inset:0;background:var(--thc-gris-sutil)"></div>' + tarj,
          'W3 · Rejilla de tarjetas', 'Programas, eventos, artículos. Todas las fotos con la misma proporción y el mismo tratamiento.',
          'Foto 16:10 (≥ 800 × 500) · color natural'),
    pieza(1440, 420, 436, f'<div style="position:absolute;inset:0;background:#fff"></div>' + equipo,
          'W4 · Rejilla de retratos', 'Equipo y profesores: recorte en círculo, B/N, sobre cuadrado de color. Mismo encuadre y escala de cara.',
          'Retrato 1:1 (≥ 480 × 480) · B/N'),
    pieza(600, 300, 276, email,
          'W5 · Cabecera de email', 'Email transaccional o de campaña. Foto con velo y una frase; el resto del email, sin fotos.',
          'Foto 600 × 300 (2:1), exportada a 1200 × 600'),
]

# Redes
RH = 400
car = (f'<div style="position:absolute;inset:0;background:{LI}"></div>'
       + svg('rizos-grandes', VO, 'left:520px;top:420px;width:520px')
       + img('retrato-silueta.png', 330, 500, 700, 850, 'bn', 'center bottom', 'object-fit:contain')
       + svg('chispas-tres', VO, 'left:250px;top:620px;width:120px')
       + txt(88, 88, 904, f'<div style="{H1R};color:{VO}">Cómo pasé de dev a PM en un año</div>', '')
       + logo('simbolo', VO, 'left:88px;bottom:88px;width:80px'))
post = (img('bodegon-portatil.jpg', 0, 0, 1080, 1080, 'bn')
        + svg('espiral-grande', LI, 'left:470px;top:190px;width:200px')
        + bottom(88, 88, 904, f'<span class="mk" style="background:{LI};color:{VO};font-size:54px;padding:14px 26px;display:inline-block">El café de antes de lanzar</span>', ''))
story = (img('documental-pizarra.jpg', 0, 0, 1080, 1920, 'bn', '50% 30%') + '<div class="velo"></div>'
         + '<div style="position:absolute;left:0;top:0;width:1080px;height:250px;background:repeating-linear-gradient(45deg,rgba(232,59,131,.35) 0 20px,transparent 20px 40px)"></div>'
         + '<div style="position:absolute;left:0;bottom:0;width:1080px;height:250px;background:repeating-linear-gradient(45deg,rgba(232,59,131,.35) 0 20px,transparent 20px 40px)"></div>'
         + bottom(88, 380, 904, f'<div class="mk" style="color:var(--thc-amarillo);font-size:56px;margin-bottom:24px">Jueves 19 h</div>'
                  f'<div style="{H1R};color:#fff">Masterclass gratuita de discovery</div>', ''))
inter = (f'<div style="position:absolute;inset:0;background:#fff"></div>'
         + f'<div style="position:absolute;left:88px;top:88px;width:904px;height:740px;overflow:hidden">' + img('documental-sala.jpg', 0, 0, 904, 740, 'calida') + '</div>'
         + txt(88, 890, 904, f'<div style="{H6S};font-size:30px;color:var(--thc-gris-oscuro);margin-bottom:20px">02 · La sesión</div>'
               f'<div style="font-size:60px;font-weight:600;line-height:1.1;letter-spacing:-.02em;color:{VO}">40 personas de producto priorizando un backlog real</div>', ''))

redes = [
    pieza(1080, 1350, round(RH * 1080 / 1350), car, 'R1 · Portada con silueta', 'Primera lámina de carrusel: titular arriba, silueta B/N sobre lima con garabatos detrás.',
          '1080 × 1350 (4:5)'),
    pieza(1080, 1350, round(RH * 1080 / 1350), inter, 'R2 · Foto enmarcada', 'Lámina interior: foto con margen de 88 px sobre blanco y texto debajo. Color natural.',
          'Foto 904 × 740 dentro de 1080 × 1350'),
    pieza(1080, 1080, RH, post, 'R3 · Bodegón intervenido', 'Post suelto: bodegón B/N, un garabato lima en la zona lisa y caja con manuscrito.',
          '1080 × 1080 (1:1)'),
    pieza(1080, 1920, round(RH * 1080 / 1920), story, 'R4 · Story con velo', 'Texto fuera de las franjas de 250 px de arriba y abajo (rayadas), que tapa la interfaz.',
          '1080 × 1920 (9:16)'),
]

body2 = ('<div class="lamina-t">Fotografía · layouts por formato</div>'
         '<div class="lamina-h">Los mismos patrones en cada lienzo, <b>con proporciones fijas</b>. Medidas a tamaño real.</div>'
         '<h3 class="sec">Slides<span>1920 × 1080, márgenes 120 / 96 px</span></h3>'
         '<div class="fila">' + ''.join(slides) + '</div>'
         '<h3 class="sec">Web y email<span>contenedor 1240 px, registro expresivo</span></h3>'
         '<div class="fila">' + ''.join(web) + '</div><div class="fila" style="margin-top:28px">' + ''.join(web2) + '</div>'
         '<h3 class="sec">Redes<span>márgenes 88 px</span></h3>'
         '<div class="fila">' + ''.join(redes) + '</div>'
         '<div class="nota">Proporciones, tamaños de origen y exportación: <b>guia/09-fotografia.md</b> (“Medidas por formato”). '
         'Fotos de ejemplo de <b>fotografia/</b>: solo ilustran.</div>')

(F / 'fotografia-layouts.html').write_text(page('Fotografía: layouts por formato', '', body2))
print('ok')
