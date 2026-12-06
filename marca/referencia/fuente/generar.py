"""PDF de referencia de la marca de The Hero Camp: marca/referencia/THC-Referencia-Marca.pdf

Junta en un solo PDF el diseño vigente, tal como está en este repositorio:
- páginas propias (portada, concepto, separadores, paleta, contraste, familias,
  escala con interletrado, cierre), hechas aquí con tokens/tokens.css y logos/;
- las láminas de ejemplos/ (sus HTML de ejemplos/fuente/), en vectorial.

Uso, desde la raíz del repo (necesita Node con Playwright y pypdf):
    # si cambiaste tokens o láminas, antes rehaz las láminas (marca/ejemplos/README.md)
    python3 -I marca/referencia/fuente/generar.py
"""
import json
import pathlib
import re
import shutil
import subprocess
import tempfile

from pypdf import PdfWriter

M = pathlib.Path(__file__).resolve().parents[2]          # marca/
F = M / 'referencia' / 'fuente'
P = F / 'paginas'
SALIDA = M / 'referencia' / 'THC-Referencia-Marca.pdf'

# ---------- tokens ----------
css = (M / 'tokens' / 'tokens.css').read_text()
HEX = dict(re.findall(r'--thc-([a-z-]+):\s*(#[0-9A-Fa-f]{6})', css))
NOMBRE = {'lima': 'Verde lima', 'verde-oscuro': 'Verde oscuro', 'verde-claro': 'Verde claro', 'rosa': 'Rosa',
          'amarillo': 'Amarillo', 'negro': 'Negro', 'gris-oscuro': 'Gris oscuro', 'gris-medio': 'Gris medio',
          'gris-claro': 'Gris claro', 'gris-sutil': 'Gris sutil', 'blanco': 'Blanco'}


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((lum(HEX[a]), lum(HEX[b])), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def r1(x):
    return f'{x:.1f}'.replace('.', ',')


def svg(ruta, clase=''):
    s = (M / ruta).read_text()
    s = re.sub(r'<\?xml.*?\?>', '', s)
    s = re.sub(r'<title>.*?</title>', '', s)
    s = re.sub(r'style="color:#003133;?"', '', s)
    s = re.sub(r'\swidth="[\d.]+" height="[\d.]+"', '', s, count=1)
    return s.replace('<svg', f'<svg class="{clase}"', 1)


HEAD = '''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>%s</title>
<link rel="stylesheet" href="../../../tokens/tokens.css">
<style>
@font-face{font-family:"DM Sans";src:url("../../../fuentes/web/dm-sans-400.woff2");font-weight:400}
@font-face{font-family:"DM Sans";src:url("../../../fuentes/web/dm-sans-600.woff2");font-weight:600}
@font-face{font-family:"DM Sans";src:url("../../../fuentes/web/dm-sans-700.woff2");font-weight:700}
@font-face{font-family:"Permanent Marker";src:url("../../../fuentes/web/permanent-marker-400.woff2")}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:var(--fuente-principal);width:1536px;height:864px;overflow:hidden;position:relative;color:var(--thc-negro);background:#fff}
html{overflow:hidden}
.pag{position:absolute;inset:0;padding:72px 80px;overflow:hidden}
.k{font-size:16px;font-weight:600;letter-spacing:var(--tracking-h6);text-transform:uppercase;color:var(--thc-gris-oscuro)}
.mk{font-family:var(--fuente-acento);text-transform:uppercase;letter-spacing:var(--tracking-acento);line-height:var(--interlinea-acento)}
.t{font-size:53px;font-weight:600;letter-spacing:var(--tracking-h1);line-height:var(--interlinea-h1);color:var(--thc-verde-oscuro);margin:12px 0 0}
.t b{font-weight:700}
.sub{font-size:20px;line-height:1.5;color:var(--thc-negro);max-width:1100px;margin-top:16px}
.pie{position:absolute;left:80px;right:80px;bottom:32px;display:flex;justify-content:space-between;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--thc-gris-oscuro)}
.lg svg{display:block;width:100%%;height:auto}
svg.g{display:block;width:100%%;height:auto}
svg.g path{fill:currentColor}
</style>%s</head><body>'''


def pagina(nombre, cuerpo, extra='', n=None):
    pie = f'<div class="pie"><span>The Hero Camp · Referencia de marca</span><span>{n}</span></div>' if n else ''
    (P / f'{nombre}.html').write_text(HEAD % (nombre, extra) + cuerpo + pie + '</body></html>')
    return P / f'{nombre}.html'


def lamina_png(nombre, ruta, titulo, ancho):
    """Envuelve una hoja que solo existe en PNG (librería de garabatos)."""
    rel = pathlib.Path('../../..') / ruta
    h = HEAD.replace('height:864px;overflow:hidden;', '') % (nombre, '')
    h = h.replace('width:1536px', f'width:{ancho + 96}px;padding:48px')
    (P / f'{nombre}.html').write_text(h + f'<div class="k" style="margin-bottom:8px">{titulo}</div>'
                                      f'<img src="{rel}" style="width:{ancho}px;display:block"></body></html>')
    return P / f'{nombre}.html'


if P.exists():
    shutil.rmtree(P)
P.mkdir(parents=True)
paginas = []
num = [1]


def add(x):
    paginas.append(x)


def n():
    num[0] += 1
    return f'{num[0]:02d}'


# ---------- portada ----------
add(pagina('00-portada', f'''<div class="pag" style="background:var(--thc-verde-oscuro)">
<div class="lg" style="position:absolute;left:80px;top:72px;width:154px">{svg('logos/svg/logo-apilado-bicolor-oscuro.svg')}</div>
<div style="position:absolute;right:-90px;top:-110px;width:640px;color:var(--thc-lima)">{svg('ilustraciones/linea/ovillo.svg', 'g')}</div>
<div style="position:absolute;left:80px;bottom:96px">
<div class="mk" style="font-size:34px;color:var(--thc-lima)">La marca en un vistazo</div>
<div style="font-size:128px;font-weight:600;letter-spacing:var(--tracking-display);line-height:var(--interlinea-display);color:#fff;margin-top:20px">Referencia<br>de marca</div>
<div style="font-size:24px;line-height:1.5;color:var(--thc-gris-medio);margin-top:28px;max-width:900px">Diseño vigente de The Hero Camp: color, tipografía, logo, ilustraciones, iconos, fotografía, elementos web y errores que evitar.</div>
</div></div>'''))

# ---------- índice y fuente de verdad ----------
SECC = ['Color', 'Tipografía', 'Logo', 'Ilustraciones', 'Iconos', 'Fotografía y layouts', 'Elementos web', 'Sí y no']
idx = ''.join(f'<div style="display:flex;gap:24px;align-items:baseline;padding:14px 0;border-top:1px solid var(--thc-gris-claro)">'
              f'<span style="font-size:16px;font-weight:600;color:var(--thc-gris-oscuro);width:40px">{i + 1:02d}</span>'
              f'<span style="font-size:28px;font-weight:600;color:var(--thc-verde-oscuro);letter-spacing:-.01em">{s}</span></div>'
              for i, s in enumerate(SECC))
add(pagina('01-indice', f'''<div class="pag" style="display:grid;grid-template-columns:1fr 1fr;gap:96px">
<div><div class="k">Antes de empezar</div><div class="t">El repositorio es la <b>fuente de verdad</b></div>
<div class="sub" style="margin-top:28px">Todo lo que ves aquí sale de la carpeta <b>marca/</b> del repositorio The-Hero-Camp: los valores, de <b>tokens/tokens.css</b>; las reglas, de <b>DESIGN.md</b> y <b>guia/</b>; las láminas, de <b>ejemplos/</b>.</div>
<div class="sub">Si algo de este PDF no coincide con el repositorio, manda el repositorio. Este documento se regenera con <b>referencia/fuente/generar.py</b>.</div>
<div style="margin-top:40px;background:var(--thc-verde-claro);padding:24px 28px;font-size:18px;line-height:1.5;color:var(--thc-verde-oscuro);max-width:560px">
Cualquier material anterior con otros colores, otra escala tipográfica o un lima distinto está desactualizado.</div></div>
<div style="padding-top:8px">{idx}</div></div>''', n=n()))

# ---------- concepto ----------
add(pagina('02-concepto', f'''<div class="pag">
<div class="k">Concepto</div><div class="t">Mismo ADN, <b>nueva energía</b></div>
<div class="sub">Dominio técnico del producto y cercanía de quien se mancha las manos. Toda pieza lleva los dos polos, y la estructura manda: el trazo humano se pone encima.</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:48px">
<div style="background:var(--thc-verde-oscuro);color:#fff;padding:40px;height:330px;position:relative">
<div class="k" style="color:var(--thc-gris-medio)">Estructura profesional</div>
<div style="font-size:40px;font-weight:600;letter-spacing:-.02em;line-height:1.15;margin-top:16px">Sabemos de producto</div>
<div style="font-size:18px;line-height:1.5;margin-top:20px;color:#fff;max-width:520px">DM Sans, retícula limpia, mucho blanco, verde oscuro, iconos de trazo fino.</div></div>
<div style="background:var(--thc-verde-claro);color:var(--thc-verde-oscuro);padding:40px;height:330px;position:relative;overflow:hidden">
<div class="k">Trazo humano</div>
<div style="font-size:40px;font-weight:600;letter-spacing:-.02em;line-height:1.15;margin-top:16px">Somos gente como tú</div>
<div style="font-size:18px;line-height:1.5;margin-top:20px;color:var(--thc-negro);max-width:440px">Permanent Marker, garabatos, fotos reales, colores de acento.</div>
<div class="mk" style="position:absolute;left:40px;bottom:36px;font-size:30px;color:var(--thc-rosa)">¡Mánchate las manos!</div>
<div style="position:absolute;right:36px;bottom:30px;width:150px;color:var(--thc-verde-oscuro)">{svg('ilustraciones/linea/sol.svg', 'g')}</div></div>
</div></div>''', n=n()))


def separador(clave, i, titulo, frase):
    return pagina(f'{clave}-sep', f'''<div class="pag" style="background:var(--thc-lima)">
<div style="position:absolute;right:80px;top:72px;width:220px;color:var(--thc-verde-oscuro);opacity:.14">{svg('logos/svg/simbolo-currentcolor.svg', 'g')}</div>
<div style="position:absolute;left:80px;bottom:110px">
<div style="font-size:24px;font-weight:600;letter-spacing:var(--tracking-h6);color:var(--thc-verde-oscuro)">{i:02d}</div>
<div style="font-size:112px;font-weight:600;letter-spacing:var(--tracking-display);line-height:var(--interlinea-display);color:var(--thc-verde-oscuro);margin-top:12px">{titulo}</div>
<div style="font-size:24px;line-height:1.5;color:var(--thc-verde-oscuro);margin-top:20px;max-width:900px">{frase}</div></div></div>''', n=n())


RASTER = set()


def lamina(nombre, raster=False):
    h = M / 'ejemplos' / 'fuente' / f'{nombre}.html'
    if raster:
        RASTER.add(h)
    return h


# ---------- 01 color ----------
add(separador('10', 1, 'Color', 'Cada fondo tiene un trabajo y el fondo decide el color del texto.'))
MARCA = [('lima', 'Acción, realce, separadores. Nunca texto sobre claro'), ('verde-oscuro', 'Fondos de peso, titulares, logo'),
         ('verde-claro', 'Fondos de realce'), ('rosa', 'Manuscrito sobre claro (≥ 24 px), foco'),
         ('amarillo', 'Pegatinas, manuscrito sobre oscuro')]
NEUTROS = [('negro', 'Texto'), ('gris-oscuro', 'Texto de apoyo'), ('gris-medio', 'Apoyo sobre verde oscuro'),
           ('gris-claro', 'Líneas y divisores'), ('gris-sutil', 'Fondos de caja'), ('blanco', 'Fondo principal')]


def rgb(h):
    return ' '.join(str(int(h[i:i + 2], 16)) for i in (1, 3, 5))


def ficha(k, uso, alto):
    h = HEX[k]
    borde = 'border:1px solid var(--thc-gris-claro);' if k in ('blanco', 'gris-sutil') else ''
    return (f'<div><div style="background:{h};height:{alto}px;{borde}"></div>'
            f'<div style="font-size:18px;font-weight:600;color:var(--thc-verde-oscuro);margin-top:12px">{NOMBRE[k]}</div>'
            f'<div style="font-size:14px;color:var(--thc-negro);margin-top:2px">{h.upper()} · RGB {rgb(h)}</div>'
            f'<div style="font-size:13px;line-height:1.4;color:var(--thc-gris-oscuro);margin-top:6px">{uso}</div></div>')


PROP = [('blanco', 30), ('verde-oscuro', 30), ('verde-claro', 23), ('lima', 8), ('gris-medio', 4), ('rosa', 2), ('amarillo', 3)]
barra = ''.join(f'<div style="flex:{p};background:{HEX[k]};{"border:1px solid var(--thc-gris-claro);" if k == "blanco" else ""}"></div>' for k, p in PROP)
add(pagina('11-paleta', f'''<div class="pag">
<div class="k">Paleta</div><div class="t">Cinco colores de marca y <b>seis neutros</b></div>
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:20px;margin-top:36px">{''.join(ficha(k, u, 150) for k, u in MARCA)}</div>
<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:20px;margin-top:28px">{''.join(ficha(k, u, 64) for k, u in NEUTROS)}</div>
<div class="k" style="margin-top:30px">Proporción en una pieza o campaña · blanco y verde oscuro ~30 % cada uno, verde claro ~23 %, lima ~8 %, neutros ~4 %, rosa y amarillo ~2 %</div>
<div style="display:flex;height:22px;margin-top:10px">{barra}</div></div>''', n=n()))

# contraste por fondo: lo permitido según guia/02-color.md, con el ratio calculado
FONDOS = [
    ('blanco', [('verde-oscuro', 'Titular'), ('negro', 'Texto'), ('gris-oscuro', 'Apoyo'), ('rosa', 'Manuscrito ≥ 24 px')],
     [('lima', 'Lima como texto'), ('gris-medio', 'Gris medio')]),
    ('verde-claro', [('verde-oscuro', 'Titular'), ('negro', 'Texto'), ('gris-oscuro', 'Apoyo'), ('rosa', 'Manuscrito ≥ 24 px')],
     [('lima', 'Lima como texto')]),
    ('verde-oscuro', [('blanco', 'Titular y texto'), ('gris-medio', 'Apoyo'), ('lima', 'Manuscrito, destacado'), ('amarillo', 'Manuscrito')],
     [('gris-oscuro', 'Gris oscuro'), ('rosa', 'Rosa como texto')]),
    ('lima', [('verde-oscuro', 'Todo el texto')], [('blanco', 'Blanco'), ('rosa', 'Rosa')]),
    ('rosa', [('blanco', 'Titulares ≥ 24 px')], [('verde-oscuro', 'Texto de lectura')]),
]


def nivel(x, grande):
    if x >= 4.5:
        return 'AA'
    if x >= 3:
        return 'AA ≥ 24 px'
    return 'No'


celdas = ''
for f, ok, no in FONDOS:
    filas = ''
    for c, uso in ok:
        x = ratio(f, c)
        mk = 'font-family:var(--fuente-acento);text-transform:uppercase;font-size:24px' if 'Manuscrito' in uso else 'font-size:22px;font-weight:600'
        filas += (f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:7px 0">'
                  f'<span style="color:{HEX[c]};{mk}">{uso}</span>'
                  f'<span style="font-size:13px;font-weight:700;color:{HEX["verde-oscuro"] if f != "verde-oscuro" else "#fff"}">{r1(x)}:1 · {nivel(x, True)}</span></div>')
    malos = ' · '.join(f'{u} {r1(ratio(f, c))}:1' for c, u in no)
    tc = '#fff' if f in ('verde-oscuro', 'rosa') else HEX['verde-oscuro']
    borde = 'border:1px solid var(--thc-gris-claro);' if f == 'blanco' else ''
    celdas += (f'<div style="background:{HEX[f]};{borde}padding:22px 24px;color:{tc}">'
               f'<div style="font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;margin-bottom:8px;opacity:.85">Sobre {NOMBRE[f].lower()}</div>'
               f'{filas}<div style="font-size:13px;line-height:1.4;margin-top:10px;padding-top:10px;border-top:1px solid currentColor;opacity:.9"><b>No:</b> {malos}</div></div>')
add(pagina('12-contraste', f'''<div class="pag">
<div class="k">Contraste (WCAG 2.2)</div><div class="t">El fondo decide <b>el color del texto</b></div>
<div class="sub" style="font-size:18px">AA pide 4,5:1 en texto normal y 3:1 en texto grande (≥ 24 px, o ≥ 18,7 px en 700). Ratios calculados con los hex de tokens/tokens.css. Gris sutil se comporta como blanco.</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:28px">{celdas}</div></div>''', n=n()))
add(lamina('combinaciones-por-fondo'))
add(lamina('secuencia'))

# ---------- 02 tipografía ----------
add(separador('20', 2, 'Tipografía', 'DM Sans para todo. Permanent Marker solo para acentos, siempre en mayúsculas.'))
add(pagina('21-familias', f'''<div class="pag" style="display:grid;grid-template-columns:1.25fr 1fr;gap:56px">
<div><div class="k">Principal · DM Sans 400, 600 y 700</div>
<div style="font-size:150px;font-weight:600;letter-spacing:-.03em;line-height:1;color:var(--thc-verde-oscuro);margin-top:24px">Aa</div>
<div style="font-size:46px;line-height:1.15;letter-spacing:-.02em;color:var(--thc-verde-oscuro);margin-top:24px">
<span style="font-weight:400">Regular 400</span><br><span style="font-weight:600">Semibold 600</span><br><span style="font-weight:700">Bold 700</span></div>
<div style="font-size:20px;line-height:1.5;margin-top:28px;max-width:640px">ABCDEFGHIJKLMNÑOPQRSTUVWXYZ<br>abcdefghijklmnñopqrstuvwxyz<br>0123456789 ¿? ¡! € % @ á é í ó ú ü</div></div>
<div style="background:var(--thc-verde-oscuro);color:#fff;padding:48px;position:relative">
<div class="k" style="color:var(--thc-gris-medio)">Acento · Permanent Marker 400</div>
<div class="mk" style="font-size:66px;color:var(--thc-lima);margin-top:36px">¿Y ahora qué?</div>
<div class="mk" style="font-size:40px;color:var(--thc-amarillo);margin-top:28px">¡Apúntate ya!</div>
<ul style="font-size:18px;line-height:1.5;margin-top:40px;padding-left:20px">
<li>Siempre en MAYÚSCULAS y recto.</li><li>≤ 30 caracteres y ≤ 20 % de la superficie.</li>
<li>Una vez por bloque. Interletrado 0 (hasta +0.02em), nunca negativo.</li>
<li>Sobre claro, en rosa y desde 24 px; sobre verde oscuro, lima o amarillo.</li></ul></div></div>''', n=n()))

ESCALA = [  # estilo, px web, móvil, slide, peso, tracking editorial/expresivo, interlineado editorial/expresivo, muestra
    ('Display', 80, 44, 160, 600, '−0.03 / −0.045em', '1.05 / 1.02', 'Portada', '-0.03em'),
    ('H1', 66, 40, 132, 600, '−0.02 / −0.04em', '1.1 / 1.05', 'Titular H1', '-0.02em'),
    ('H2', 40, 32, 80, 400, '−0.02 / −0.04em', '1.15 / 1.1', 'Titular de sección', '-0.02em'),
    ('H3', 32, 26, 64, 600, '−0.01 / −0.03em', '1.2 / 1.15', 'Subtítulo H3', '-0.01em'),
    ('H4', 24, 22, 48, 600, '−0.01 / −0.02em', '1.25 / 1.2', 'Subtítulo H4', '-0.01em'),
    ('H5', 20, 18, 40, 600, '0 / −0.01em', '1.3', 'Subtítulo H5', '0'),
    ('H6', 16, 14, 32, 600, '+0.06em', '1.3', 'ETIQUETA · KICKER', '0.06em'),
    ('Body L', 18, 18, 36, 400, '0', '1.5', 'Entradilla para abrir un bloque', '0'),
    ('Body M', 16, 16, 32, 400, '0', '1.5', 'Texto de lectura por defecto', '0'),
    ('Body S', 14, 14, 28, 400, '0', '1.45', 'Texto secundario', '0'),
    ('Body XS', 12, 12, 24, 400, '0 (+0.08em en mayúsculas)', '1.4', 'Notas al pie y créditos', '0'),
    ('Botón L / M', 16, 16, '—', 700, '0', '1.2', 'Apúntate', '0'),
    ('Overline', 18, 18, 36, 400, '0 (hasta +0.02em)', '1.1', 'EL KICKER MANUSCRITO', '0'),
]
filas = ''
for est, w, mo, sl, pe, tr, il, mu, trv in ESCALA:
    fam = 'font-family:var(--fuente-acento);text-transform:uppercase;color:var(--thc-rosa)' if est == 'Overline' else ''
    tam = min(w, 56)
    filas += (f'<tr><td style="font-weight:600;color:var(--thc-verde-oscuro)">{est}</td>'
              f'<td><div style="font-size:{tam}px;font-weight:{pe};letter-spacing:{trv};line-height:1.05;color:var(--thc-verde-oscuro);white-space:nowrap;{fam}">{mu}</div></td>'
              f'<td>{w}</td><td>{mo}</td><td>{sl}</td><td>{pe}</td><td>{tr}</td><td>{il}</td></tr>')
add(pagina('22-escala', f'''<style>
table{{border-collapse:collapse;width:100%;margin-top:22px;font-size:14px}}
th{{text-align:left;font-size:11px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--thc-gris-oscuro);padding:0 10px 8px 0;border-bottom:2px solid var(--thc-verde-oscuro)}}
td{{padding:5px 10px 5px 0;border-bottom:1px solid var(--thc-gris-claro);vertical-align:middle;color:var(--thc-negro)}}
</style><div class="pag" style="padding-top:56px">
<div class="k">Escala, interletrado e interlineado</div><div class="t" style="font-size:44px">Cuanto más grande, <b>más apretado</b></div>
<table><tr><th>Estilo</th><th>Muestra (Display y H1 a 56 px)</th><th>Web px</th><th>Móvil</th><th>Slide ×2</th><th>Peso</th><th>Tracking editorial / expresivo</th><th>Interlineado</th></tr>{filas}</table>
<div style="font-size:13px;color:var(--thc-gris-oscuro);margin-top:12px">Editorial: slides y documentos. Expresivo: web, campañas y redes (clase .registro-expresivo). Redes ×2,25. Tracking en em e interlineado sin unidad: valen en cualquier formato.</div></div>''', n=n()))
add(lamina('jerarquia-tipografica'))

# ---------- 03 logo ----------
add(separador('30', 3, 'Logo', 'Apilado, símbolo arriba, horizontal y símbolo. Bicolor con el símbolo en lima.'))
add(lamina('logo'))

# ---------- 04 ilustraciones ----------
add(separador('40', 4, 'Ilustraciones', 'Garabatos que acompañan e ilustraciones de línea que protagonizan. Una por pieza.'))
add(lamina_png('41-garabatos', 'ilustraciones/_hoja-principal.png', 'Librería principal · ilustraciones/*.svg', 1440))
add(lamina('hoja-linea'))
add(lamina('ilustraciones-de-linea'))

# ---------- 05 iconos ----------
add(separador('50', 5, 'Iconos', 'Phosphor, peso light, en el color del texto. Función, no emoción.'))
add(lamina('iconografia'))
add(M / 'iconos' / 'fuente-hoja.html')

# ---------- 06 fotografía ----------
add(separador('60', 6, 'Fotografía y layouts', 'Fotos reales. B/N si llevan algo encima; el único velo es verde oscuro al 78 %.'))
add(lamina('fotografia-tratamiento', raster=True))
add(lamina('imagenes-en-composicion', raster=True))
add(lamina('fotografia-layouts', raster=True))

# ---------- 07 elementos web ----------
add(separador('70', 7, 'Elementos web', 'Registro expresivo: bordes de 2 px, sombras sólidas, un primario lima por vista.'))
add(lamina('elementos-web'))

# ---------- 08 sí y no ----------
add(separador('80', 8, 'Sí y no', 'Los errores que más se repiten, con su corrección.'))
add(lamina('si-y-no'))

# ---------- cierre ----------
add(pagina('99-cierre', f'''<div class="pag" style="background:var(--thc-verde-oscuro)">
<div class="lg" style="position:absolute;left:80px;top:72px;width:154px">{svg('logos/svg/logo-apilado-bicolor-oscuro.svg')}</div>
<div style="position:absolute;left:80px;bottom:110px;color:#fff">
<div class="mk" style="font-size:34px;color:var(--thc-amarillo)">¿Dudas?</div>
<div style="font-size:72px;font-weight:600;letter-spacing:-.02em;line-height:1.1;margin-top:16px">Mira el repositorio:<br>The-Hero-Camp, carpeta <span style="color:var(--thc-lima)">marca/</span></div>
<div style="font-size:22px;line-height:1.5;color:var(--thc-gris-medio);margin-top:24px">DESIGN.md · guia/ · tokens/ · logos/ · fuentes/ · ilustraciones/ · iconos/ · ejemplos/</div></div></div>'''))

# ---------- render y unión ----------
with tempfile.TemporaryDirectory() as tmp:
    lista = [{'html': str(h), 'pdf': f'{tmp}/{i:03d}.pdf', 'raster': h in RASTER} for i, h in enumerate(paginas)]
    (pathlib.Path(tmp) / 'lista.json').write_text(json.dumps(lista))
    subprocess.run(['node', str(F / 'renderizar.js'), f'{tmp}/lista.json'], check=True)
    w = PdfWriter()
    for x in lista:
        w.append(x['pdf'])
    w.add_metadata({'/Title': 'The Hero Camp · Referencia de marca', '/Author': 'The Hero Camp'})
    with open(SALIDA, 'wb') as f:
        w.write(f)
print(f'{SALIDA.relative_to(M.parent)}: {len(paginas)} páginas')
