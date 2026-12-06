import re,os,sys
import pathlib
M=str(pathlib.Path(__file__).resolve().parents[2])
def svg(name,sub=''):
    p=f'{M}/ilustraciones/{sub}{name}.svg'
    s=open(p).read()
    s=re.sub(r'<\?xml.*?\?>','',s)
    s=re.sub(r'style="color:#003133;?"','',s)
    return s.replace('<svg','<svg class="g"',1)
def logo(kind='simbolo'):
    s=open(f'{M}/logos/svg/{kind}-currentcolor.svg').read()
    return s.replace('<svg','<svg class="logo"',1)
HEAD='''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>%s</title>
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
.mk{font-family:var(--fuente-acento);text-transform:uppercase}
.dest{background:linear-gradient(transparent 62%%,var(--thc-lima) 62%% 92%%,transparent 92%%)}
.g{display:block;width:100%%;height:auto}
.g path,.g *{fill:currentColor}
.logo{display:block;height:auto}
.nota{font-size:13px;line-height:1.4;color:var(--thc-gris-oscuro);margin-top:10px}
</style>%s</head><body>'''
def page(title,w,css,body):
    return HEAD%(title,w,css)+body+'</body></html>'

# ---------- 1. Combinaciones por fondo ----------
fondos=[
 # nombre, bg, kicker, titular, texto, apoyo, manuscrito color, destacado style, boton, garabato color, logo color, regla
 ('Blanco','#FFFFFF','var(--thc-gris-oscuro)','var(--thc-verde-oscuro)','var(--thc-negro)','var(--thc-gris-oscuro)','var(--thc-rosa)','sub','lima','var(--thc-lima)','var(--thc-verde-oscuro)','Fondo por defecto: leer y trabajar.'),
 ('Gris sutil','#F4F6F5','var(--thc-gris-oscuro)','var(--thc-verde-oscuro)','var(--thc-negro)','var(--thc-gris-oscuro)','var(--thc-rosa)','sub','lima','var(--thc-verde-oscuro)','var(--thc-verde-oscuro)','Cajas y áreas dentro de una pieza blanca.'),
 ('Verde claro','#EAFFBF','var(--thc-gris-oscuro)','var(--thc-verde-oscuro)','var(--thc-negro)','var(--thc-gris-oscuro)','var(--thc-verde-oscuro)','sub','oscuro','var(--thc-verde-oscuro)','var(--thc-verde-oscuro)','Realce: la solución, lo recomendado, lo que se lleva.'),
 ('Verde oscuro','#003133','var(--thc-gris-medio)','#FFFFFF','#FFFFFF','var(--thc-gris-medio)','var(--thc-amarillo)','lima','lima-b','var(--thc-lima)','var(--thc-lima)','Peso: abrir, cerrar, mensajes clave, ofertas.'),
 ('Lima','#98DA01','var(--thc-verde-oscuro)','var(--thc-verde-oscuro)','var(--thc-verde-oscuro)','var(--thc-verde-oscuro)','var(--thc-verde-oscuro)','none','oscuro','var(--thc-verde-oscuro)','var(--thc-verde-oscuro)','Cambio de ritmo: separadores, banda de cifras. Poco texto.'),
 ('Rosa','#E83B83','#FFFFFF','#FFFFFF','#FFFFFF','#FFFFFF','#FFFFFF','none','none','var(--thc-verde-oscuro)','#FFFFFF','Excepción: un separador o una creatividad. Solo texto grande.'),
]
cards=''
for n,bg,k,t,tx,ap,mk,dst,btn,gc,lc,regla in fondos:
    if dst=='sub': h=f'Del curso al <span class="dest">impacto</span>'
    elif dst=='lima': h=f'Del curso al <span style="color:var(--thc-lima)">impacto</span>'
    else: h='Del curso al impacto'
    texto='' if n=='Rosa' else f'<p style="color:{tx};font-size:16px;line-height:1.5;margin-top:14px">Cada programa es parte de una hoja de ruta, no una formación suelta.</p><p style="color:{ap};font-size:14px;margin-top:8px">Texto de apoyo · 12 semanas</p>'
    if btn=='lima': b='<span class="btn" style="background:var(--thc-lima);color:var(--thc-verde-oscuro)">Ver programas →</span>'
    elif btn=='lima-b': b='<span class="btn" style="background:var(--thc-lima);color:var(--thc-verde-oscuro)">Ver programas →</span>'
    elif btn=='oscuro': b='<span class="btn" style="background:var(--thc-verde-oscuro);color:#fff">Ver programas →</span>'
    else: b=''
    cards+=f'''<div class="card" style="background:{bg}">
 <div class="top"><span style="color:{k}" class="kick">KICKER · H6</span><span style="color:{lc};width:44px">{logo()}</span></div>
 <div class="mk" style="color:{mk};font-size:22px;margin-top:26px">¿Y ahora qué?</div>
 <div class="tit" style="color:{t}">{h}</div>{texto}
 <div style="margin-top:22px">{b}</div>
 <div class="gar" style="color:{gc}">{svg("rayo-relleno")}</div>
 <div class="nm"><b>{n}</b> {regla}</div>
</div>'''
css='''<style>.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.card{position:relative;height:430px;padding:28px;overflow:hidden;border:1px solid var(--thc-gris-claro)}
.top{display:flex;justify-content:space-between;align-items:center}.kick{font-size:12px;font-weight:600;letter-spacing:.06em}
.tit{font-size:36px;font-weight:600;line-height:1.1;letter-spacing:-.02em;margin-top:6px;max-width:80%}
.btn{display:inline-block;font-weight:700;font-size:15px;padding:10px 16px}
.gar{position:absolute;right:22px;bottom:58px;width:54px;transform:rotate(8deg)}
.nm{position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid var(--thc-gris-claro);padding:10px 28px;font-size:13px;color:var(--thc-gris-oscuro)}.nm b{color:var(--thc-verde-oscuro);margin-right:6px}</style>'''
open(f'{M}/ejemplos/fuente/combinaciones-por-fondo.html','w').write(page('Combinaciones por fondo',1440,css,
 '<div class="lamina-t">Color · combinaciones por fondo</div><div class="lamina-h">El fondo decide <b>todo lo demás</b>: titular, texto, apoyo, manuscrito, acción, garabato y logo.</div><div class="grid">'+cards+'</div>'))

# ---------- 2. Jerarquía tipográfica ----------
# Usa los tokens de interletrado e interlineado (guia/03-tipografia.md); la tarjeta va en registro editorial.
def jer(bg,head,sub,body,call,foot,kick,callc,label):
    return f'''<div class="j" style="background:{bg}">
<div style="color:{kick}" class="k">CONCEPTO · H6 kicker</div>
<div class="mk" style="color:{callc};font-size:24px;margin-top:28px">Mismo ADN</div>
<div class="tt" style="color:{head};font-weight:600;margin-top:6px">De cursos a un ecosistema</div>
<div class="tt" style="color:{sub};font-weight:400">de crecimiento</div>
<div style="color:{body};font-size:20px;line-height:var(--interlinea-body-l);margin-top:30px;max-width:520px">Cada programa se entiende como parte de una hoja de ruta, conectado con el valor real que el alumno aporta a su empresa.</div>
<div style="color:{foot};font-size:13px;line-height:var(--interlinea-body-xs);margin-top:40px">Nota al pie · Body XS · fuente: Figma del rebranding</div>
<div class="lab">{label}</div></div>'''
css2='''<style>.row{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.j{position:relative;padding:40px;height:540px}
.k{font-size:13px;font-weight:600;letter-spacing:var(--tracking-h6);line-height:var(--interlinea-h6)}
.mk{letter-spacing:var(--tracking-acento);line-height:var(--interlinea-acento)}
.tt{font-size:40px;letter-spacing:var(--tracking-h1);line-height:var(--interlinea-h1)}
.lab{position:absolute;bottom:16px;right:20px;font-size:12px;opacity:.6;color:inherit}</style>'''
b2=jer('#F4F6F5','var(--thc-verde-oscuro)','var(--thc-verde-oscuro)','var(--thc-negro)','','var(--thc-gris-oscuro)','var(--thc-gris-oscuro)','var(--thc-rosa)','')
b2+=jer('#003133','#fff','#fff','#fff','','var(--thc-gris-medio)','var(--thc-gris-medio)','var(--thc-lima)','')
b2+=jer('#EAFFBF','var(--thc-verde-oscuro)','var(--thc-verde-oscuro)','var(--thc-negro)','','var(--thc-gris-oscuro)','var(--thc-gris-oscuro)','var(--thc-verde-oscuro)','')
leg='''<div class="leg"><span><b>Kicker</b> H6 mayúsculas o Permanent Marker</span><span><b>Callout</b> Permanent Marker, ≤30 caracteres, uno</span><span><b>Headline</b> DM Sans 600</span><span><b>Sub</b> mismo tamaño y color que el titular, en 400</span><span><b>Body</b> DM Sans 400, negro o blanco</span><span><b>Footnote</b> Body XS, gris oscuro o gris medio</span></div>'''
css2+='''<style>.leg{display:flex;flex-wrap:wrap;gap:10px 28px;margin-top:24px;font-size:14px;color:var(--thc-gris-oscuro)}.leg b{color:var(--thc-verde-oscuro)}</style>'''
# Interletrado e interlineado: cada nivel escrito con sus valores, editorial y expresivo
niveles=[
 # nombre, estilo de muestra, texto, tracking ed, lh ed, tracking ex, lh ex, nota
 ('Display','font-size:80px;font-weight:600','Más allá<br>del curso','display','−0.03em','1.05','−0.045em','1.02','80 px · titular de portada'),
 ('H1','font-size:66px;font-weight:600','Aprende<br>haciendo','h1','−0.02em','1.1','−0.04em','1.05','66 px'),
 ('H2','font-size:40px;font-weight:400','Lo que te llevas <b>a tu equipo</b>','h2','−0.02em','1.15','−0.04em','1.1','40 px · la expresión clave en 700'),
 ('H3','font-size:32px;font-weight:600','Sesiones en directo','h3','−0.01em','1.2','−0.03em','1.15','32 px'),
 ('H6 · kicker','font-size:16px;font-weight:600;text-transform:uppercase','Programa · 12 semanas','h6','+0.06em','1.3','+0.06em','1.3','16 px · +0.08em si va a 12 px'),
 ('Body M','font-size:16px;font-weight:400;max-width:420px','Cada programa es parte de una hoja de ruta, conectado con el valor real que el alumno aporta a su empresa.','body-m','0','1.5','0','1.5','16 px · 1.35 si el cuerpo va a 30–40 px'),
 ('Permanent Marker','font-size:24px;font-family:var(--fuente-acento);text-transform:uppercase','¿Y ahora qué?','acento','0','1.1','0','1.1','24 px · nunca negativo; hasta +0.02em'),
 ('Cifra','font-size:56px;font-weight:700;font-variant-numeric:tabular-nums','+1.200','cifra','−0.04em','1','−0.05em','1','56 px · números tabulares'),
]
filas=''
for n,est,txt,tok,te,le,tx,lx,nota in niveles:
    trk=f'var(--tracking-{tok})' if tok not in ('body-m',) else 'var(--tracking-texto)'
    lh=f'var(--interlinea-{tok})'
    muestra=lambda cls: f'<div class="{cls}"><div style="{est};letter-spacing:{trk};line-height:{lh};color:var(--thc-verde-oscuro)">{txt}</div></div>'
    filas+=f'''<div class="fila"><div class="nv"><b>{n}</b><span>{nota}</span></div>
{muestra('m')}<div class="v">{te}<br><small>{le}</small></div>
{muestra('m registro-expresivo')}<div class="v">{tx}<br><small>{lx}</small></div></div>'''
tabla=f'''<div class="lamina-t" style="margin-top:56px">Interletrado e interlineado por nivel</div>
<div class="cab"><span></span><span>Editorial · slides y documentos</span><span>tracking<br>interlínea</span><span>Expresivo · web y redes</span><span>tracking<br>interlínea</span></div>{filas}'''
css2+='''<style>.cab,.fila{display:grid;grid-template-columns:190px 1fr 96px 1fr 96px;gap:24px;align-items:center}
.cab{font-size:12px;font-weight:600;letter-spacing:var(--tracking-etiqueta-xs);text-transform:uppercase;color:var(--thc-gris-oscuro);padding:12px 0;border-bottom:2px solid var(--thc-verde-oscuro)}
.fila{padding:18px 0;border-bottom:1px solid var(--thc-gris-claro)}
.nv b{display:block;font-size:15px;color:var(--thc-verde-oscuro)}.nv span{font-size:13px;color:var(--thc-gris-oscuro);line-height:1.4}
.m b{font-weight:700}.m{background:var(--thc-gris-sutil);padding:16px 20px}
.v{font-size:15px;font-weight:600;color:var(--thc-verde-oscuro);font-variant-numeric:tabular-nums}.v small{font-size:15px;font-weight:400;color:var(--thc-gris-oscuro)}</style>'''
escala=[
 # nivel, estilo, web, movil, slide
 ('Display','font-weight:600',80,44,160),('H1','font-weight:600',66,40,132),('H2','font-weight:400',40,32,80),
 ('H3','font-weight:600',32,26,64),('H4','font-weight:600',24,22,48),('H5','font-weight:600',20,18,40),
 ('H6','font-weight:600;text-transform:uppercase;letter-spacing:var(--tracking-h6)',16,14,32),
 ('Body L','font-weight:400',18,18,36),('Body M','font-weight:400',16,16,32),('Body S','font-weight:400',14,14,28),('Body XS','font-weight:400',12,12,24),
 ('Overline','font-family:var(--fuente-acento);text-transform:uppercase',18,18,36),
]
fe=''
for n,est,w,mv,sl in escala:
    fe+=f'''<div class="ef"><b>{n}</b><div class="em" style="{est};font-size:{w}px;color:var(--thc-verde-oscuro)">Aprende haciendo</div><span>{w}</span><span{' class="ig"' if mv==w else ''}>{mv}</span><span>{sl}</span></div>'''
tabla+=f'''<div class="lamina-t" style="margin-top:56px">Escala · web en escritorio (Figma), móvil y slide</div>
<div class="ec"><span></span><span>Muestra a tamaño web</span><span>Web</span><span>Móvil ≤ 760</span><span>Slide ×2</span></div>{fe}
<div class="nota">En móvil solo bajan los titulares; cuerpo, botones y manuscrito se quedan igual. El interletrado y el interlineado de cada nivel no cambian con el tamaño. Botón L / M: 16 / 14 px en 700.</div>'''
css2+='''<style>.ec,.ef{display:grid;grid-template-columns:120px 1fr 90px 110px 90px;gap:24px;align-items:center}
.ec{font-size:12px;font-weight:600;letter-spacing:var(--tracking-etiqueta-xs);text-transform:uppercase;color:var(--thc-gris-oscuro);padding:12px 0;border-bottom:2px solid var(--thc-verde-oscuro)}
.ef{padding:10px 0;border-bottom:1px solid var(--thc-gris-claro)}.ef b{font-size:15px;color:var(--thc-verde-oscuro)}
.em{white-space:nowrap;overflow:hidden;line-height:1.15}.ef span{font-size:15px;font-weight:600;color:var(--thc-verde-oscuro);font-variant-numeric:tabular-nums}.ef span.ig{font-weight:400;color:var(--thc-gris-oscuro)}</style>'''
open(f'{M}/ejemplos/fuente/jerarquia-tipografica.html','w').write(page('Jerarquía tipográfica',1440,css2,
 '<div class="lamina-t">Tipografía · jerarquía en los tres fondos principales</div><div class="lamina-h">Seis niveles, <b>dos fuentes</b>. El color de cada nivel cambia con el fondo; el tamaño, el peso, el interletrado y el interlineado no.</div><div class="row">'+b2+'</div>'+leg+tabla))

# ---------- 3. Sí / No ----------
pairs=[
 ('Lima como texto sobre claro (1,7:1, no se lee)','<div style="background:#fff;padding:30px"><div style="font-size:40px;font-weight:600;color:var(--thc-lima)">Da el salto a Product Lead</div></div>',
  'Lima detrás, como subrayado de rotulador','<div style="background:#fff;padding:30px"><div style="font-size:40px;font-weight:600;color:var(--thc-verde-oscuro)">Da el salto a <span class="dest">Product Lead</span></div></div>'),
 ('Texto oscuro sobre verde oscuro','<div style="background:#003133;padding:30px"><div style="font-size:40px;font-weight:600;color:var(--thc-negro)">Nueva edición</div><p style="color:var(--thc-gris-oscuro);margin-top:8px">Empieza el 12 de enero</p></div>',
  'Blanco, gris medio y lima sobre verde oscuro','<div style="background:#003133;padding:30px"><div style="font-size:40px;font-weight:600;color:#fff">Nueva <span style="color:var(--thc-lima)">edición</span></div><p style="color:var(--thc-gris-medio);margin-top:8px">Empieza el 12 de enero</p></div>'),
 ('Manuscrito largo y repetido','<div style="background:#fff;padding:30px"><div class="mk" style="color:var(--thc-rosa);font-size:26px">Aprende a priorizar con criterio y a decir que no</div><div class="mk" style="color:var(--thc-rosa);font-size:26px;margin-top:10px">¡Apúntate ya!</div></div>',
  'Un manuscrito corto por bloque','<div style="background:#fff;padding:30px"><div class="mk" style="color:var(--thc-rosa);font-size:24px">¡Apúntate ya!</div><div style="font-size:34px;font-weight:600;color:var(--thc-verde-oscuro);margin-top:4px">Aprende a priorizar con criterio</div></div>'),
 ('Garabato enorme encima del título','<div style="background:var(--thc-lima);padding:30px;position:relative;height:190px;overflow:hidden"><div style="position:absolute;left:40px;top:-10px;width:260px;color:var(--thc-verde-oscuro)">'+svg('espiral-grande')+'</div><div style="position:absolute;bottom:26px;font-size:32px;font-weight:600;color:var(--thc-verde-oscuro)">4. Prioriza qué problema atacar</div></div>',
  'Garabato en la esquina opuesta, sangrando','<div style="background:var(--thc-lima);padding:30px;position:relative;height:190px;overflow:hidden"><div style="position:absolute;right:-30px;top:-30px;width:190px;color:var(--thc-verde-oscuro)">'+svg('espiral-grande')+'</div><div style="position:absolute;bottom:26px;font-size:32px;font-weight:600;color:var(--thc-verde-oscuro)">4. Prioriza qué problema atacar</div></div>'),
 ('Grises y negros inventados, sombra difuminada','<div style="background:#fff;padding:30px"><div style="padding:20px;box-shadow:0 10px 30px rgba(0,0,0,.18);border-radius:12px"><div style="font-size:26px;font-weight:700;color:#000">Product Leadership</div><p style="color:#999;margin-top:6px">70 horas · online</p></div></div>',
  'Neutros de la paleta, registro expresivo','<div style="background:#fff;padding:30px"><div style="padding:20px;border:2px solid var(--thc-verde-oscuro);box-shadow:5px 5px 0 var(--thc-verde-oscuro)"><div style="font-size:26px;font-weight:700;color:var(--thc-verde-oscuro)">Product Leadership</div><p style="color:var(--thc-gris-oscuro);margin-top:6px">70 horas · online</p></div></div>'),
 ('Rosa como fondo de un bloque de texto','<div style="background:var(--thc-rosa);padding:30px"><p style="color:#fff;font-size:16px;line-height:1.5">Os pediremos feedback honesto de las sesiones, ya que nos ayuda mucho a mejorar la calidad de las formaciones.</p></div>',
  'Rosa en detalle; el texto sobre claro','<div style="background:#fff;padding:30px"><div class="mk" style="color:var(--thc-rosa);font-size:22px">Feedback</div><p style="color:var(--thc-negro);font-size:16px;line-height:1.5;margin-top:4px">Os pediremos feedback honesto de las sesiones, ya que nos ayuda mucho a mejorar la calidad de las formaciones.</p></div>'),
]
rows=''
for nn,nh,sn,sh in pairs:
    rows+=f'<div class="p"><div class="tag no">No</div><div class="box">{nh}</div><div class="cap">{nn}</div></div><div class="p"><div class="tag si">Sí</div><div class="box">{sh}</div><div class="cap">{sn}</div></div>'
css3='<style>.sn{display:grid;grid-template-columns:1fr 1fr;gap:20px 28px}.p{position:relative}.box{border:1px solid var(--thc-gris-claro)}.box>div{min-height:190px}.cap{font-size:14px;color:var(--thc-gris-oscuro);margin-top:8px}.tag{position:absolute;top:-10px;left:-10px;z-index:2;font-weight:700;font-size:13px;padding:3px 10px;color:#fff}.no{background:var(--thc-rosa)}.si{background:var(--thc-verde-oscuro)}</style>'
open(f'{M}/ejemplos/fuente/si-y-no.html','w').write(page('Sí y no',1440,css3,
 '<div class="lamina-t">Reglas · lo que sí y lo que no</div><div class="lamina-h">Los errores <b>más frecuentes</b> y cómo se corrigen.</div><div class="sn">'+rows+'</div>'))

# ---------- 4. Secuencia ----------
def sl(bg,inner): return f'<div class="s" style="background:{bg}">{inner}</div>'
s=''
s+=sl('#003133',f'<div class="lg" style="color:var(--thc-lima)">{logo()}</div><div class="gr" style="color:var(--thc-lima);width:30%;right:6%;top:10%">{svg("avion-de-papel")}</div><div class="bt"><div style="width:40px;height:4px;background:var(--thc-lima);margin-bottom:12px"></div><div class="mk" style="color:var(--thc-lima);font-size:22px">Sesión estratégica:</div><div class="h" style="color:#fff">Impulso al modelo de producto</div></div><div class="cap">1 · Portada oscura</div>')
s+=sl('#FFFFFF',f'<div class="lg" style="color:var(--thc-verde-oscuro)">{logo()}</div><div style="font-size:12px;font-weight:600;letter-spacing:.08em;color:var(--thc-gris-oscuro)">CONTEXTO</div><div class="h2" style="color:var(--thc-verde-oscuro)">Tres bases del <b>nuevo enfoque</b></div><div class="cols"><div><b>Ecosistema</b><p>Cada programa, parte de una hoja de ruta.</p></div><div><b>Impacto</b><p>Resultados, no temarios.</p></div><div><b>Compañía</b><p>Un mentor, no una escuela más.</p></div></div><div class="cap">2 · Contenido</div>')
s+=sl('#98DA01',f'<div class="lg" style="color:var(--thc-verde-oscuro);top:auto;bottom:8%">{logo()}</div><div class="gr" style="color:var(--thc-verde-oscuro);width:42%;right:-6%;top:-12%">{svg("bucles-grandes")}</div><div class="bt"><div class="h" style="color:var(--thc-verde-oscuro)">2. Prioriza qué problema atacar</div></div><div class="cap">3 · Separador</div>')
s+=sl('#FFFFFF',f'<div class="lg" style="color:var(--thc-verde-oscuro)">{logo()}</div><div class="h2" style="color:var(--thc-verde-oscuro)">Qué cambia</div><div class="two"><div style="background:var(--thc-gris-sutil);padding:16px"><b style="color:var(--thc-gris-oscuro)">Antes</b><p>Temario de 40 puntos</p></div><div style="background:var(--thc-verde-claro);padding:16px"><b style="color:var(--thc-verde-oscuro)">Ahora</b><p>3 resultados medibles</p></div></div><div class="mk" style="color:var(--thc-rosa);font-size:20px;margin-top:18px">← esto es lo que se lleva</div><div class="cap">4 · Contenido con realce</div>')
s+=sl('#003133',f'<div class="lg" style="color:var(--thc-lima)">{logo()}</div><div class="mid"><div class="h" style="color:#fff;text-align:center">Las reglas están para entenderlas y luego <span style="color:var(--thc-lima)">romperlas con criterio</span></div></div><div class="cap">5 · Mensaje</div>')
s+=sl('#F4F6F5',f'<div class="lg" style="color:var(--thc-verde-oscuro)">{logo()}</div><div class="gr" style="color:var(--thc-rosa);width:16%;right:12%;top:30%">{svg("corazon-cometa")}</div><div class="bt"><div class="mk" style="color:var(--thc-rosa);font-size:22px">¡Gracias!</div><div class="h" style="color:var(--thc-verde-oscuro)">Nos vemos en la próxima</div></div><div class="cap">6 · Cierre</div>')
css4='''<style>.seq{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}.s{position:relative;aspect-ratio:16/9;padding:7%;overflow:hidden;outline:1px solid var(--thc-gris-claro);font-size:14px;color:var(--thc-negro)}
.lg{position:absolute;top:6%;right:5%;width:7%}.gr{position:absolute}.bt{position:absolute;left:7%;bottom:12%;right:30%}.h{font-size:30px;font-weight:600;line-height:1.1;letter-spacing:-.02em}
.h2{font-size:26px;font-weight:400;letter-spacing:-.02em;margin-top:6px}.h2 b{font-weight:700}.cols{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:22px}.cols b{color:var(--thc-verde-oscuro)}.cols p{font-size:13px;margin-top:4px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:18px}.mid{position:absolute;inset:0;display:grid;place-items:center;padding:0 12%}
.cap{position:absolute;left:0;bottom:0;background:#fff;color:var(--thc-gris-oscuro);font-size:11px;padding:3px 8px}</style>'''
open(f'{M}/ejemplos/fuente/secuencia.html','w').write(page('Secuencia',1440,css4,
 '<div class="lamina-t">Composición · una secuencia de seis piezas (16:9)</div><div class="lamina-h">Alterna fondos, <b>nunca dos oscuros seguidos</b>; el lima solo en el separador; un garabato donde toca.</div><div class="seq">'+s+'</div>'))
print('ok')
