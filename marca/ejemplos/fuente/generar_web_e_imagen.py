"""Láminas 5 y 6: imágenes en la composición y elementos web.
Escribe ejemplos/fuente/imagenes-en-composicion.html y elementos-web.html.
Uso: python3 -I ejemplos/fuente/generar_web_e_imagen.py  (y luego capturar.js)"""
import re, pathlib
M = pathlib.Path(__file__).resolve().parents[2]
F = M / 'ejemplos' / 'fuente'


def svg(name, cls='g'):
    s = (M / 'ilustraciones' / f'{name}.svg').read_text()
    s = re.sub(r'<\?xml.*?\?>', '', s)
    s = re.sub(r'style="color:#003133;?"', '', s)
    return s.replace('<svg', f'<svg class="{cls}"', 1)


def logo(kind='simbolo'):
    s = (M / 'logos' / 'svg' / f'{kind}-currentcolor.svg').read_text()
    return s.replace('<svg', '<svg class="logo"', 1)


HEAD = '''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>%s</title>
<link rel="stylesheet" href="../../tokens/tokens.css">%s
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
.mk{font-family:var(--fuente-acento);text-transform:uppercase}
.g{display:block;width:100%%;height:auto}
.g path,.g *{fill:currentColor}
.logo{display:block;height:auto}
.nota{font-size:13px;line-height:1.45;color:var(--thc-gris-oscuro);margin-top:10px}
.nota b{color:var(--thc-negro)}
%s
</style></head><body>'''


def page(title, css, body, extra=''):
    return HEAD % (title, extra, css) + body + '</body></html>'


FOTO = '../../fotografia/'

# ---------------- 5. Imágenes en la composición ----------------
css5 = '''
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:28px 24px}
.t{position:relative;aspect-ratio:16/9;overflow:hidden;border:1px solid var(--thc-gris-claro)}
.t img{display:block}
.cap{margin-top:12px;font-size:15px;line-height:1.4}
.cap b{display:block;font-size:16px;color:var(--thc-verde-oscuro);margin-bottom:2px}
.lbl{position:absolute;left:0;bottom:0;background:#fff;font-size:11px;padding:3px 7px;color:var(--thc-gris-oscuro)}
.bn{filter:grayscale(1) contrast(1.05)}
.velo{position:absolute;inset:0;background:var(--thc-verde-oscuro);opacity:.78}
.no{position:relative}
.no::after{content:"NO";position:absolute;top:10px;right:10px;background:var(--thc-rosa);color:#fff;font-weight:700;font-size:13px;padding:4px 8px}
h3.sec{font-size:15px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--thc-gris-oscuro);margin:40px 0 16px}
'''


def t5(inner, label):
    return f'<div class="t">{inner}<span class="lbl">{label}</span></div>'


tiles = [
    (t5(f'''<img src="{FOTO}documental-sala.jpg" class="bn" style="width:100%;height:100%;object-fit:cover">
<div class="velo"></div>
<div style="position:absolute;left:28px;bottom:34px;right:28px;color:#fff">
<div class="mk" style="color:var(--thc-lima);font-size:18px;margin-bottom:6px">Bloque 2</div>
<div style="font-size:30px;font-weight:600;line-height:1.1;letter-spacing:-.02em">Prioriza qué problema atacar</div></div>
<div style="position:absolute;right:24px;top:22px;width:34px;color:var(--thc-lima)">{logo()}</div>''', 'Figma: 07-ejemplo-separador-foto'),
     '1 · Foto a sangre con velo verde oscuro',
     'Portadas, separadores y mensajes con foto. Foto en B/N, velo verde oscuro al 70–85 %, texto blanco y un acento en lima. Documental o bodegón.'),
    (t5(f'''<div style="display:grid;grid-template-columns:1fr 1fr;height:100%">
<div style="padding:28px;display:flex;flex-direction:column;justify-content:center;gap:10px;background:#fff">
<div style="font-size:12px;font-weight:600;letter-spacing:.06em;color:var(--thc-gris-oscuro)">MÉTODO</div>
<div style="font-size:21px;font-weight:600;line-height:1.15;color:var(--thc-verde-oscuro)">Aprender haciendo, con casos reales</div>
<div style="font-size:12px;line-height:1.4">Algo que usar el lunes.</div></div>
<img src="{FOTO}documental-pizarra.jpg" style="width:100%;height:100%;object-fit:cover"></div>''', 'Web y slides de contenido'),
     '2 · Foto al lado del texto',
     'Contenido con una imagen que lo prueba. Mitad o tercio de la pieza, a sangre por su lado. Color natural. El texto nunca encima.'),
    (t5(f'''<div style="height:100%;background:var(--thc-verde-oscuro);display:grid;grid-template-columns:1.15fr 1fr;align-items:center;padding:0 30px;gap:20px">
<div style="color:#fff"><div style="font-size:13px;font-weight:600;margin-bottom:10px">Nos acompañará</div>
<div class="mk" style="color:var(--thc-lima);font-size:26px;line-height:1.05">Fulanita de Tal</div>
<div style="font-size:13px;margin-top:8px;color:var(--thc-gris-claro)">Product Lead · Empresa</div></div>
<div style="position:relative;padding:10px">
<svg viewBox="0 0 100 100" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;overflow:visible"><path d="M3 4 L97 2 L98 97 L2 98 Z" fill="none" stroke="var(--thc-lima)" stroke-width="1.2" vector-effect="non-scaling-stroke" transform="rotate(-2 50 50)"/></svg>
<img src="{FOTO}retrato-brazos-cruzados.jpg" class="bn" style="width:100%;aspect-ratio:1;object-fit:cover;object-position:70% 30%;position:relative">
<div style="position:absolute;left:-30px;top:-22px;width:40px;color:var(--thc-lima)">{svg('rayo-contorno')}</div></div></div>''', 'Figma: 07-ejemplo-ponente'),
     '3 · Retrato B/N con marco dibujado',
     'Ponentes, profesores, testimonios. Retrato en B/N, marco a mano y un garabato en lima o rosa. Nombre en manuscrito, una vez.'),
    (t5(f'''<img src="{FOTO}bodegon-portatil.jpg" class="bn" style="width:100%;height:100%;object-fit:cover">
<div style="position:absolute;left:46%;top:16%;width:70px;color:var(--thc-lima);transform:rotate(-8deg)">{svg('espiral-grande')}</div>
<div class="mk" style="position:absolute;left:26px;bottom:30px;background:var(--thc-lima);color:var(--thc-verde-oscuro);font-size:20px;padding:6px 12px">El café de antes de lanzar</div>''', 'Figma: 05-foto-ejemplos'),
     '4 · Bodegón B/N intervenido',
     'Redes y fondos. Bodegón en B/N como lienzo; encima un garabato y, si hace falta, un texto corto sobre una caja de color. Solo en zonas lisas de la foto.'),
    (t5(f'''<div style="height:100%;background:var(--thc-gris-sutil);display:flex;align-items:center;justify-content:center;gap:24px;padding:20px">
<div class="thc-web" style="width:56%"><div class="thc-tarjeta" style="box-shadow:4px 4px 0 var(--thc-verde-oscuro)">
<img src="{FOTO}documental-pantalla.jpg" style="aspect-ratio:16/8">
<div class="thc-tarjeta-cuerpo" style="padding:12px 14px;gap:4px"><h3 style="font-size:15px">Product Discovery</h3><p style="font-size:12px;line-height:1.4">8 semanas · online en directo</p></div></div></div></div>''', 'Web: tarjetas de programa y evento'),
     '5 · Foto en tarjeta (web)',
     'Solo en el registro expresivo. La foto va dentro de la tarjeta, con el mismo borde de 2 px y la sombra sólida. Proporción fija para toda la rejilla.'),
    (t5(f'''<div style="height:100%;background:#fff;display:flex;align-items:center;justify-content:center;gap:20px">
{''.join(f'<div style="width:118px"><div style="background:{bg};aspect-ratio:1;display:grid;place-items:center"><img src="{FOTO}retrato-recortado-{i}.png" style="width:84%;display:block"></div><div style="font-size:12px;font-weight:600;margin-top:6px;color:var(--thc-verde-oscuro)">Nombre Apellido</div><div style="font-size:11px;color:var(--thc-gris-oscuro)">Profesor/a</div></div>' for i,bg in [(1,'var(--thc-verde-claro)'),(2,'var(--thc-lima)'),(3,'var(--thc-gris-sutil)')])}</div>''', 'Web: equipo y profesores'),
     '6 · Retrato B/N en círculo (web)',
     'Rejillas de personas (equipo, profesores), como en la web. Retrato en B/N recortado en círculo, sobre un fondo de marca. Mismo encuadre para todos: cara centrada, de hombros arriba.'),
]

nos = [
    (t5(f'<img src="{FOTO}no-stock-edificio.jpg" style="width:100%;height:100%;object-fit:cover"><div style="position:absolute;left:26px;bottom:30px;color:#fff;font-size:26px;font-weight:600;line-height:1.1">Transforma tu empresa</div>', 'Stock genérico'),
     'Stock que no dice nada', 'Edificios, aviones, apretones de manos. No hay oficio ni personas: cualquier marca podría usarla.'),
    (t5(f'<img src="{FOTO}documental-sala.jpg" style="width:100%;height:100%;object-fit:cover"><div style="position:absolute;left:26px;top:40px;color:#fff;font-size:28px;font-weight:600;line-height:1.1;width:70%">Prioriza qué problema atacar</div>', 'Sin velo'),
     'Texto sobre una foto cargada', 'Sin velo y sobre la zona con más detalle: no se lee. O velo verde oscuro, o el texto al lado.'),
    (t5(f'<img src="{FOTO}documental-pizarra.jpg" style="width:100%;height:100%;object-fit:cover;filter:hue-rotate(220deg) saturate(1.6)"><div style="position:absolute;inset:0;background:linear-gradient(135deg,#7b2ff7aa,#f107a3aa)"></div>', 'Tinte y degradado'),
     'Tintes y degradados fuera de paleta', 'Duotonos morados, degradados, filtros de Instagram. El único velo es verde oscuro; el único filtro, el B/N.'),
]


def card(tile, title, txt, no=False):
    cls = ' class="no"' if no else ''
    return f'<div{cls}>{tile}<div class="cap"><b>{title}</b>{txt}</div></div>'


body5 = ('<div class="lamina-t">Fotografía · la imagen en la composición</div>'
         '<div class="lamina-h">Seis maneras de usar una foto. <b>Una foto por pieza</b>, y el texto nunca compite con ella.</div>'
         '<div class="grid">' + ''.join(card(*x) for x in tiles) + '</div>'
         '<h3 class="sec">Lo que no se hace</h3>'
         '<div class="grid">' + ''.join(card(*x, no=True) for x in nos) + '</div>'
         '<div class="nota" style="margin-top:28px">Fotos de ejemplo tomadas de la web actual (<b>fotografia/</b>), solo para ilustrar los tratamientos. Estilos de foto y criterios: <b>guia/09-fotografia.md</b>. Referencias del Figma: <b>referencias/05-foto-*.jpg</b>, <b>07-ejemplo-separador-foto.jpg</b>, <b>07-ejemplo-ponente.jpg</b>.</div>')

(F / 'imagenes-en-composicion.html').write_text(page('Imágenes en la composición', css5, body5,
    '\n<link rel="stylesheet" href="../../tokens/componentes-web.css">'))

# ---------------- 6. Elementos web ----------------
css6 = '''
.blk{border-top:2px solid var(--thc-verde-oscuro);padding-top:18px;margin-bottom:40px}
.blk>h3{font-size:15px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--thc-verde-oscuro);margin-bottom:20px}
.row{display:flex;flex-wrap:wrap;gap:28px 32px;align-items:flex-end}
.it{display:grid;gap:10px;justify-items:start}
.it>small{font-size:12px;color:var(--thc-gris-oscuro)}
.cols{display:grid;grid-template-columns:repeat(4,1fr);gap:28px}
.cols3{display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:32px;align-items:start}
.oscuro{background:var(--thc-verde-oscuro);padding:24px;display:flex;gap:28px;align-items:center}
/* estados estáticos para la lámina */
.s-hover.thc-boton--secundario{background:var(--thc-verde-claro)}
.s-hover .thc-flecha{transform:translate(2px,-2px)}
.s-activo{transform:translate(3px,3px);box-shadow:none!important}
.s-foco{box-shadow:4px 4px 0 var(--thc-rosa)!important}
.s-foco-campo{box-shadow:4px 4px 0 var(--thc-lima)}
'''
b = lambda cls, txt, arrow=True, extra='': f'<button class="thc-boton {cls}" {extra}>{txt}{" <span class=\"thc-flecha\">↗</span>" if arrow else ""}</button>'
it = lambda inner, cap: f'<div class="it">{inner}<small>{cap}</small></div>'

body6 = f'''<div class="lamina-t">Web · botones, formularios, navegación y contenido</div>
<div class="lamina-h">Registro expresivo: <b>borde de 2 px, sombra sólida y esquinas rectas</b>. Un único botón lima por vista.</div>
<div class="thc-web">

<div class="blk"><h3>Botones</h3>
<div class="row" style="margin-bottom:28px">
{it(b('thc-boton--l','Apúntate ya'),'Primario L · lima · la acción principal, una por vista')}
{it(b('','Ver programa'),'Primario M')}
{it(b('thc-boton--oscuro','Hablemos'),'Oscuro · acción secundaria fuerte')}
{it(b('thc-boton--secundario','Descargar temario',False),'Secundario · blanco')}
{it('<a class="thc-enlace" href="#">Ver todas las fechas</a>','Enlace · acción terciaria')}
</div>
<div class="row">
{it(b('thc-boton--secundario','Normal',False),'Reposo')}
{it(b('thc-boton--secundario s-hover','Encima',False),'Hover: fondo verde claro (o flecha que se mueve)')}
{it(b('thc-boton--secundario s-activo','Pulsado',False),'Activo: se hunde, pierde la sombra')}
{it(b('thc-boton--secundario s-foco','Foco',False),'Foco de teclado: la sombra pasa a rosa')}
{it(b('','Agotado',False,'disabled'),'Deshabilitado: gris, sin sombra')}
<div class="it"><div class="oscuro thc-sobre-oscuro">{b('','Apúntate')}{b('thc-boton--secundario','Más info',False)}<a class="thc-enlace" style="color:#fff" href="#">Enlace</a></div><small>Sobre verde oscuro: el lima sigue siendo el primario; borde y sombra pasan a blanco; el secundario, transparente</small></div>
</div></div>

<div class="blk"><h3>Formularios</h3>
<div class="cols">
<div class="thc-campo"><label class="thc-etiqueta">Nombre</label><input class="thc-entrada" placeholder="Cómo te llamas"><span class="thc-ayuda">Etiqueta siempre visible, encima</span></div>
<div class="thc-campo"><label class="thc-etiqueta">Email de empresa</label><input class="thc-entrada s-foco-campo" value="ana@empresa.com"><span class="thc-ayuda">Foco: sombra sólida lima</span></div>
<div class="thc-campo thc-campo--error"><label class="thc-etiqueta">Teléfono</label><input class="thc-entrada" value="6123"><span class="thc-error">Faltan cifras: son 9 números</span></div>
<div class="thc-campo"><label class="thc-etiqueta">Empresa</label><input class="thc-entrada" disabled value="Rellenado desde tu cuenta"><span class="thc-ayuda">Deshabilitado</span></div>
<div class="thc-campo"><label class="thc-etiqueta">Programa</label><select class="thc-selector"><option>Product Management</option></select></div>
<div class="thc-campo" style="grid-column:span 2"><label class="thc-etiqueta">¿Qué quieres resolver?</label><textarea class="thc-area" style="min-height:96px" placeholder="Cuéntanos tu caso en dos líneas"></textarea></div>
<div style="display:grid;gap:12px;align-content:start">
<label class="thc-opcion"><input type="checkbox" checked> Acepto la política de privacidad</label>
<label class="thc-opcion"><input type="checkbox"> Quiero recibir la newsletter</label>
<label class="thc-opcion"><input type="radio" name="r" checked> Online en directo</label>
<label class="thc-opcion"><input type="radio" name="r"> Presencial</label>
<label class="thc-opcion" style="align-items:center"><input class="thc-interruptor" type="checkbox" checked> Avisarme de nuevas fechas</label>
</div>
<div class="thc-campo" style="grid-column:span 2"><label class="thc-etiqueta">Newsletter</label><div class="thc-fila"><input class="thc-entrada" placeholder="Tu email"><button class="thc-boton thc-boton--compacto">Suscribirme</button></div><span class="thc-ayuda">El borde es de la fila; el botón compacto va dentro, con su borde y su sombra</span></div>
</div></div>

<div class="blk"><h3>Navegación</h3>
<div class="thc-cabecera" style="border:2px solid var(--thc-verde-oscuro);margin-bottom:24px">
<div style="display:flex;align-items:center;width:40px;color:var(--thc-verde-oscuro)">{logo()}</div>
<nav><a href="#" aria-current="page">Programas</a><a href="#">Empresas</a><a href="#">Profesores</a><a href="#">Blog</a><a href="#">Eventos</a></nav>
<a class="thc-boton thc-boton--oscuro thc-boton--compacto" href="#">Contacto</a></div>
<div class="row">
{it('<div class="thc-pestanas" role="tablist"><button role="tab" aria-selected="true">Para empresas</button><button role="tab" aria-selected="false">Para personas</button></div>','Pestañas: la elegida en verde oscuro con línea lima')}
{it('<span style="font-size:14px;color:var(--thc-gris-oscuro)">Inicio <span style="margin:0 6px">/</span> Programas <span style="margin:0 6px">/</span> <b style="color:var(--thc-verde-oscuro)">Product Discovery</b></span>','Migas: gris oscuro, la actual en verde oscuro')}
</div></div>

<div class="blk"><h3>Contenido</h3>
<div class="cols3">
<div class="thc-tarjeta"><img src="{FOTO}documental-pantalla.jpg"><div class="thc-tarjeta-cuerpo"><span class="thc-chip thc-chip--realce" style="justify-self:start">Online en directo</span><h3>Product Discovery</h3><p>Valida problemas antes de construir. 8 semanas con casos reales.</p><a class="thc-enlace" href="#">Ver programa</a></div></div>
<div style="display:grid;gap:24px">
<div class="thc-acordeon"><details><summary>¿Cuánto dura el programa?</summary></details><details open><summary>¿Hay becas?</summary><p>Sí: Becas Top Talent, hasta el 50 %. Se piden en el formulario de admisión.</p></details></div>
<div class="row" style="gap:16px">
<a class="thc-novedad" href="#"><span>Nuevo</span><span>Curso de IA para PMs →</span></a>
<span class="thc-pegatina">Últimas plazas</span></div>
<div class="row" style="gap:8px"><span class="thc-chip">Producto</span><span class="thc-chip thc-chip--realce">Recomendado</span><span class="thc-chip thc-chip--oscuro">Empresas</span></div>
</div>
<div style="display:grid;gap:14px">
<div class="thc-aviso"><b>Información</b><span>La sesión se graba y queda disponible 30 días.</span></div>
<div class="thc-aviso thc-aviso--exito"><b>Hecho</b><span>Tu plaza está reservada. Te hemos enviado un email.</span></div>
<div class="thc-aviso thc-aviso--atencion"><b>Atención</b><span>Quedan 3 plazas para la edición de marzo.</span></div>
<div class="thc-aviso thc-aviso--error"><b>No se ha enviado</b><span>Revisa los campos marcados y vuelve a intentarlo.</span></div>
</div></div></div>

</div>
<div class="nota">CSS de referencia: <b>tokens/componentes-web.css</b> (clases thc-*). Reglas y cuándo usar cada elemento: <b>guia/11-elementos-web.md</b>. Origen: la web en producción, pasada a los tokens de la marca.</div>'''

(F / 'elementos-web.html').write_text(page('Elementos web', css6, body6,
    '\n<link rel="stylesheet" href="../../tokens/componentes-web.css">'))
print('ok')
