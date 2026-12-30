#!/usr/bin/env python3
"""Catálogo de componentes de thc-web. Cada componente es un archivo de componentes/.

  python3 catalogo.py lista [palabra]                     componentes, con para qué sirven y qué piden
  python3 catalogo.py montar CARPETA comp1 comp2 …        página nueva con esos componentes, en ese orden, y todo lo que necesita
  python3 catalogo.py partir CARPETA pagina               página nueva a partir de una entera de web/ (inicio, curso, empresas, blog, articulo, contacto)
  python3 catalogo.py nuevo nombre-del-componente [CARPETA]   plantilla de un componente nuevo (por defecto, en componentes/)
  python3 catalogo.py comprobar [archivo.html …]          revisa que cumplan las reglas (sin argumentos, todos)
  python3 catalogo.py indice                              regenera README.md y la vista index.html
"""
import os, re, shutil, sys
A = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(A, 'componentes'); W = os.path.join(A, '..', 'web')
FAM = {'cabecera': 'Cabecera y avisos', 'portada': 'Portadas', 'datos': 'Datos y cifras', 'oferta': 'Oferta', 'contenido': 'Contenido', 'personas': 'Personas', 'confianza': 'Confianza', 'cierre': 'Preguntas y contacto', 'editorial': 'Blog y artículos', 'pie': 'Pie'}
CAMPOS = ['nombre', 'familia', 'sirve', 'pide', 'varia', 'origen']

def lee(f):
    s = open(f, encoding='utf-8').read(); m = re.match(r'\s*<!--(.*?)-->\s*', s, re.S)
    d = dict(re.findall(r'^(\w+): *(.*)$', m[1], re.M)) if m else {}
    d['html'] = s[m.end():] if m else s; d['id'] = os.path.basename(f)[:-5]; return d
def todos():
    L = [lee(os.path.join(C, f)) for f in sorted(os.listdir(C)) if f.endswith('.html')]
    return sorted(L, key=lambda d: (list(FAM).index(d['familia']) if d.get('familia') in FAM else 99, d['id']))
def separa(h):
    return '\n'.join(re.findall(r'<style>(.*?)</style>', h, re.S)).strip(), re.sub(r'<style>.*?</style>\s*', '', h, flags=re.S).strip()

def escribe(dest, titulo, estilos, cuerpo):
    if os.path.exists(os.path.join(dest, 'index.html')): sys.exit(f'Ya hay un index.html en {dest}: elige otra carpeta.')
    os.makedirs(os.path.join(dest, 'img'), exist_ok=True); os.makedirs(os.path.join(dest, 'fuentes'), exist_ok=True)
    for f in ('web.css', 'fuentes.css', 'movimiento.js'): shutil.copy(os.path.join(W, f), dest)
    for f in os.listdir(os.path.join(W, 'fuentes')): shutil.copy(os.path.join(W, 'fuentes', f), os.path.join(dest, 'fuentes'))
    for f in set(re.findall(r'img/([\w.-]+)', cuerpo + open(os.path.join(W, 'web.css'), encoding='utf-8').read())):
        if os.path.exists(os.path.join(W, 'img', f)): shutil.copy(os.path.join(W, 'img', f), os.path.join(dest, 'img'))
    open(os.path.join(dest, 'pagina.css'), 'w', encoding='utf-8').write('/* Lo propio de esta página. Colores, solo con las variables de fuentes.css y web.css. */\n' + estilos + '\n')
    open(os.path.join(dest, 'index.html'), 'w', encoding='utf-8').write(f'<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{titulo}</title>\n<link rel="stylesheet" href="fuentes.css">\n<link rel="stylesheet" href="web.css">\n<link rel="stylesheet" href="pagina.css">\n</head>\n{cuerpo}\n</html>\n')
    print('Lista en', dest)

def montar(dest, ids):
    est, cab, main, pie = [], [], [], []
    for i in ids:
        f = os.path.join(C, i + '.html')
        if not os.path.exists(f): sys.exit(f'No existe «{i}». Míralos con: catalogo.py lista')
        d = lee(f); e, h = separa(d['html'])
        if e: est.append(f'/* {i} */\n{e}')
        (cab if d['familia'] == 'cabecera' else pie if d['familia'] == 'pie' else main).append(f'<!-- {i} -->\n{h}')
    escribe(dest, 'The Hero Camp', '\n'.join(est), '<body class="mezcla">\n' + '\n'.join(cab) + '\n<main id="contenido">\n' + '\n\n'.join(main) + '\n</main>\n' + '\n'.join(pie) + '\n<script src="movimiento.js" defer></script>\n</body>')
def partir(dest, pag):
    s = open(os.path.join(W, pag + '.html'), encoding='utf-8').read(); escribe(dest, 'The Hero Camp', '', re.search(r'<body.*</body>', s, re.S)[0])

def comprobar(fs):
    mal = 0
    for f in fs:
        d = lee(f); p = [f'falta «{c}»' for c in CAMPOS if not d.get(c)]; h = d['html']
        if d.get('familia') not in FAM: p.append('familia desconocida: usa ' + ', '.join(FAM))
        if re.search(r'#[0-9a-fA-F]{3,8}\b(?=[^<>]*[;}])', '\n'.join(re.findall(r'<style>.*?</style>', h, re.S))) or re.search(r'style="[^"]*#[0-9a-fA-F]{3}|rgba?\(', h): p.append('color escrito a mano: usa las variables de la marca')
        if '<script' in h: p.append('lleva un script: el movimiento va en web/movimiento.js')
        if re.search(r'(src|href)="(https?:|//|mailto:|tel:)', h): p.append('lleva un enlace externo o un contacto')
        if re.search(r'rotate\((?!0)', h): p.append('lleva algo girado: el texto no se gira')
        if len(re.findall(r'<(section|div|ul|dl|article)\b', h)) and re.search(r'<style>[^@]*?(^|\})\s*(h[1-6]|p|a|ul|li|img|section|div)\s*[,{]', h, re.M): p.append('su estilo cambia etiquetas sueltas: ponle una clase propia')
        for i in re.findall(r'img/([\w.-]+)', h):
            if not os.path.exists(os.path.join(W, 'img', i)) and not os.path.exists(os.path.join(os.path.dirname(f), 'img', i)): p.append('no está la imagen ' + i)
        if p: mal += 1; print(d['id'] + ': ' + '; '.join(p))
    print(f'{len(fs)} componentes, {mal} con fallos'); return mal

def indice():
    L = todos(); o = ['# Catálogo de componentes', '', f'{len(L)} componentes, cada uno en un archivo de `componentes/` con su código. Para verlos, abre `index.html`. Esta página la escribe `catalogo.py indice`: no la edites a mano.', '', 'Es un punto de partida, no una lista cerrada. En `../SKILL.md` está cómo combinarlos, variarlos y añadir uno nuevo.', '']
    v = []; est = []; fam = None
    for d in L:
        if d['familia'] != fam:
            fam = d['familia']; o += ['' if o[-1] else '', f'## {FAM[fam]}', '', '| Componente | Para qué sirve | Qué pide | Cómo varía | Origen |', '| --- | --- | --- | --- | --- |']; v.append(f'<h2 class="cat-familia" id="{fam}">{FAM[fam]}</h2>')
        o.append(f"| `{d['id']}` · {d['nombre']} | {d['sirve']} | {d['pide']} | {d['varia']} | {d['origen']} |")
        e, h = separa(d['html']); est.append(e); h = re.sub(r'(["(])img/', r'\1../web/img/', h)
        v.append(f'<div class="cat-ficha" id="c-{d["id"]}"><p><b>{d["id"]}</b> {d["nombre"]}. {d["sirve"]}. Pide: {d["pide"].lower()}.</p></div>\n<div class="cat-pieza">{h}</div>')
    open(os.path.join(A, 'README.md'), 'w', encoding='utf-8').write(re.sub(r'\n{3,}', '\n\n', '\n'.join(o)) + '\n')
    css = '.cat-familia{padding:72px 40px 16px;font-size:48px!important;background:var(--thc-blanco)}.cat-ficha{background:var(--thc-blanco);padding:24px 40px;border-top:1px solid var(--thc-gris-claro)}.cat-ficha p{font-size:16px;max-width:900px}.cat-ficha b{background:var(--thc-verde-claro);padding:4px 10px;margin-right:8px}.cat-pieza{position:relative;transform:translateZ(0);overflow:clip}.cat-indice{display:flex;flex-wrap:wrap;gap:8px 20px;padding:24px 40px;background:var(--thc-blanco);font-size:16px}.cat-indice a{text-decoration:underline}'
    open(os.path.join(A, 'index.html'), 'w', encoding='utf-8').write('<!doctype html>\n<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Catálogo de componentes · The Hero Camp</title>\n<link rel="stylesheet" href="../web/fuentes.css"><link rel="stylesheet" href="../web/web.css">\n<style>' + '\n'.join(x for x in est if x) + '\n' + css + '</style></head><body class="mezcla">\n<nav class="cat-indice">' + ''.join(f'<a href="#{k}">{FAM[k]}</a>' for k in FAM) + '</nav>\n' + '\n'.join(v) + '\n<script src="../web/movimiento.js" defer></script></body></html>\n')
    print(len(L), 'componentes en README.md e index.html')

NUEVO = '''<!--
nombre: Nombre que se entiende
familia: contenido
sirve: Qué ayuda a contar
pide: Cuánto contenido necesita para quedar bien
varia: Qué se puede cambiar
origen: propio
-->
<style>
.cx-{i} {{ display: grid; gap: 24px; }}
@media (max-width: 760px) {{ .cx-{i} {{ gap: 16px; }} }}
</style>
<section class="section"><div class="wrap cx-{i}">
<p class="cx-manuscrito">Manuscrito</p>
<h2>Titular con <span class="cx-marca">su expresión</span></h2>
</div></section>
'''
if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__)
    elif a[0] == 'lista':
        for d in todos():
            if len(a) < 2 or a[1].lower() in str(d).lower(): print(f"{d['id']:28} {d['sirve']}. Pide: {d['pide'].lower()}.")
    elif a[0] == 'montar' and len(a) > 2: montar(a[1], a[2:])
    elif a[0] == 'partir' and len(a) == 3: partir(a[1], a[2])
    elif a[0] == 'nuevo' and len(a) > 1:
        f = os.path.join(a[2] if len(a) > 2 else C, a[1] + '.html')
        if os.path.exists(f): sys.exit('Ya existe ' + f)
        open(f, 'w', encoding='utf-8').write(NUEVO.format(i=a[1])); print('Escribe el componente en', f, 'y luego: catalogo.py comprobar', f)
    elif a[0] == 'comprobar': sys.exit(1 if comprobar(a[1:] or [os.path.join(C, d['id'] + '.html') for d in todos()]) else 0)
    elif a[0] == 'indice': indice()
    else: print(__doc__)
