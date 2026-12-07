#!/usr/bin/env python3
"""Busca y descarga fotos de banco (Pexels o Pixabay) para una pieza de THC.

Primero, el banco que viene con la marca (marca/fotografia/banco/): fotos ya
descargadas, con índice y créditos, que se usan sin red ni clave:
  python3 buscar-foto.py banco --uso pausa --orientacion vertical
  python3 buscar-foto.py usar taza-azul-sobre-mesa --a assets/pausa.jpg

Solo si ninguna del banco encaja y hay red y clave, buscar fuera.
Solo con la biblioteca estándar de Python. Cada biblioteca pide una clave
gratuita, que se pasa como variable de entorno (nunca se guarda en el repo ni en
la pieza):
  PEXELS_API_KEY   (pexels.com/api, la fuente por defecto)
  PIXABAY_KEY      (pixabay.com/api/docs)

Buscar (imprime una lista JSON con ref, autor, atribución, enlaces y vista previa):
  python3 buscar-foto.py buscar "hands writing on whiteboard with sticky notes" --orientacion landscape --n 6
  python3 buscar-foto.py buscar "open notebook on desk" --fuente pixabay

Descargar la elegida (la guarda y apunta el crédito en ORIGEN.md, junto al archivo):
  python3 buscar-foto.py descargar pexels:1234567 --a assets/mesa-de-trabajo.jpg

Las fotos se descargan y se guardan con la pieza (nada se enlaza a la biblioteca):
Pixabay no permite el hotlinking permanente y así la pieza se exporta sin red.
Cada pieza lleva el crédito (campo `atribucion`) con un enlace visible a la
biblioteca; Pexels lo exige y Pixabay pide indicar de dónde salen las imágenes.

Códigos de salida: 0 bien; 2 falta la clave; 3 sin red o bloqueada; 4 la API
respondió con un error; 5 fuente o referencia no válida.
"""
import argparse
import datetime
import json
import os
import shutil
import sys
import urllib.error
import urllib.parse
import urllib.request

UA = {"User-Agent": "thc-skills/1.0"}
FUENTES = {
    "pexels": {"clave": "PEXELS_API_KEY", "api": os.environ.get("PEXELS_API_URL", "https://api.pexels.com").rstrip("/"), "nombre": "Pexels", "licencia": "Pexels License", "web": "https://www.pexels.com"},
    "pixabay": {"clave": "PIXABAY_KEY", "api": os.environ.get("PIXABAY_API_URL", "https://pixabay.com").rstrip("/"), "nombre": "Pixabay", "licencia": "Pixabay Content License", "web": "https://pixabay.com"},
}


def salir(codigo, mensaje):
    print(mensaje, file=sys.stderr)
    sys.exit(codigo)


def clave(fuente):
    var = FUENTES[fuente]["clave"]
    k = os.environ.get(var, "").strip()
    if not k:
        salir(2, f"Falta {var}. Es gratis: crea la clave en {FUENTES[fuente]['web']} (ver guia/09-fotografia.md).")
    return k


def pedir(url, cabeceras=None, binario=False):
    req = urllib.request.Request(url, headers={**UA, **(cabeceras or {})})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            datos = r.read()
            return datos if binario else json.loads(datos.decode("utf-8") or "{}")
    except urllib.error.HTTPError as e:
        salir(4, f"{urllib.parse.urlsplit(url).netloc} respondió {e.code}: {e.reason}")
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        salir(3, f"No se puede alcanzar {urllib.parse.urlsplit(url).netloc} ({e}). Sin red o bloqueada desde aquí.")


def pexels_a_dict(p):
    return {
        "ref": f"pexels:{p['id']}",
        "descripcion": p.get("alt") or "",
        "autor": p.get("photographer") or "autor desconocido",
        "enlace_autor": p.get("photographer_url"),
        "enlace_foto": p.get("url"),
        "vista": (p.get("src") or {}).get("medium"),
        "ancho": p.get("width"),
        "alto": p.get("height"),
        "color": p.get("avg_color"),
    }


def pixabay_a_dict(p):
    return {
        "ref": f"pixabay:{p['id']}",
        "descripcion": p.get("tags") or "",
        "autor": p.get("user") or "autor desconocido",
        "enlace_autor": f"https://pixabay.com/users/{p.get('user')}-{p.get('user_id')}/",
        "enlace_foto": p.get("pageURL"),
        "vista": p.get("webformatURL"),
        "ancho": p.get("imageWidth"),
        "alto": p.get("imageHeight"),
        "color": None,
    }


def buscar(a):
    f = a.fuente
    if f == "pexels":
        q = {"query": a.consulta, "per_page": a.n}
        if a.orientacion:
            q["orientation"] = {"landscape": "landscape", "portrait": "portrait", "squarish": "square"}[a.orientacion]
        d = pedir(f"{FUENTES[f]['api']}/v1/search?{urllib.parse.urlencode(q)}", {"Authorization": clave(f)})
        fotos = [pexels_a_dict(p) for p in d.get("photos", [])]
    else:
        q = {"key": clave(f), "q": a.consulta, "per_page": max(a.n, 3), "image_type": "photo", "safesearch": "true"}
        if a.orientacion in ("landscape", "portrait"):
            q["orientation"] = "horizontal" if a.orientacion == "landscape" else "vertical"
        d = pedir(f"{FUENTES[f]['api']}/api/?{urllib.parse.urlencode(q)}")
        fotos = [pixabay_a_dict(p) for p in d.get("hits", [])[: a.n]]
    for x in fotos:
        x["atribucion"] = f"Foto de {x['autor']} en {FUENTES[f]['nombre']}"
        x["fuente"] = FUENTES[f]["nombre"]
        x["enlace_fuente"] = FUENTES[f]["web"]
    if not fotos:
        salir(0, "Sin resultados: prueba con otra consulta, más concreta y en inglés.")
    json.dump(fotos, sys.stdout, ensure_ascii=False, indent=2)
    print()


def descargar(a):
    if ":" not in a.ref:
        salir(5, "La referencia es fuente:id, por ejemplo pexels:1234567")
    f, id_ = a.ref.split(":", 1)
    if f not in FUENTES:
        salir(5, "Fuente desconocida: pexels o pixabay")
    if f == "pexels":
        p = pedir(f"{FUENTES[f]['api']}/v1/photos/{urllib.parse.quote(id_)}", {"Authorization": clave(f)})
        url, autor, pagina = p["src"]["large2x"], p["photographer"], p["url"]
    else:
        h = pedir(f"{FUENTES[f]['api']}/api/?{urllib.parse.urlencode({'key': clave(f), 'id': id_})}").get("hits") or []
        if not h:
            salir(5, f"Pixabay no devuelve la imagen {id_}")
        url, autor, pagina = h[0]["largeImageURL"], h[0]["user"], h[0]["pageURL"]
    destino = a.a
    os.makedirs(os.path.dirname(destino) or ".", exist_ok=True)
    with open(destino, "wb") as fh:
        fh.write(pedir(url, binario=True))
    origen = os.path.join(os.path.dirname(destino) or ".", "ORIGEN.md")
    with open(origen, "a", encoding="utf-8") as fh:
        fh.write(f"- `{os.path.basename(destino)}`: {autor}, {pagina} ({FUENTES[f]['licencia']}, {datetime.date.today()})\n")
    print(f"Guardada en {destino}; crédito añadido a {origen}")
    print(f"Crédito para la pieza: Foto de {autor} en {FUENTES[f]['nombre']} ({FUENTES[f]['web']})")


def carpeta_banco():
    aqui = os.path.dirname(os.path.abspath(__file__))
    # en el zip de la skill: ./marca/fotografia/banco; en el repo: marca/skills/thc-estilos -> marca/fotografia/banco
    for c in (os.path.join(aqui, "marca", "fotografia", "banco"), os.path.join(aqui, "..", "..", "fotografia", "banco")):
        if os.path.isfile(os.path.join(c, "indice.json")):
            return os.path.normpath(c)
    salir(5, "No encuentro marca/fotografia/banco/indice.json")


def cargar_banco():
    c = carpeta_banco()
    with open(os.path.join(c, "indice.json"), encoding="utf-8") as fh:
        return c, json.load(fh)


def banco(a):
    _, fotos = cargar_banco()
    sal = []
    for f in fotos:
        if a.uso and a.uso not in f["usos"]:
            continue
        if a.orientacion and f["orientacion"] != a.orientacion:
            continue
        if a.texto and a.texto.lower() not in (f["nombre"] + " " + f["escena"]).lower():
            continue
        if not a.con_avisos and f.get("revisar"):
            continue
        sal.append({k: f[k] for k in ("nombre", "estilo", "orientacion", "escena", "usos", "personas", "tono", "avisos", "revisar") if k in f})
    print(json.dumps(sal, ensure_ascii=False, indent=1))


def usar(a):
    c, fotos = cargar_banco()
    f = next((x for x in fotos if x["nombre"] == a.nombre), None)
    if not f:
        salir(5, f"No hay '{a.nombre}' en el banco. Pide la lista con: banco")
    destino = a.a
    os.makedirs(os.path.dirname(destino) or ".", exist_ok=True)
    shutil.copyfile(os.path.join(c, f["archivo"]), destino)
    origen = os.path.join(os.path.dirname(destino) or ".", "ORIGEN.md")
    with open(origen, "a", encoding="utf-8") as fh:
        fh.write(f"- `{os.path.basename(destino)}`: {f['autor']}, {f['enlace_foto']} (Pexels License, banco de THC, {datetime.date.today()})\n")
    print(f"Copiada en {destino}; crédito añadido a {origen}")
    print(f"Crédito para la pieza: {f['credito']} (https://www.pexels.com)")
    if f.get("avisos"):
        print("Avisos: " + " ".join(f["avisos"]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="orden", required=True)
    k = sub.add_parser("banco", help="lista las fotos del banco de la marca (sin red)")
    k.add_argument("--uso", help="foto-mensaje, lado-foto, pausa, separador, fondo-textura, hero-web")
    k.add_argument("--orientacion", choices=["horizontal", "vertical"])
    k.add_argument("--texto", help="palabra en el nombre o la escena")
    k.add_argument("--con-avisos", action="store_true", help="incluye también las marcadas para revisar")
    k.set_defaults(f=banco)
    u = sub.add_parser("usar", help="copia una foto del banco a la pieza y apunta el crédito")
    u.add_argument("nombre")
    u.add_argument("--a", required=True, help="archivo de destino, p. ej. assets/pausa.jpg")
    u.set_defaults(f=usar)
    b = sub.add_parser("buscar")
    b.add_argument("consulta")
    b.add_argument("--fuente", default="pexels", choices=list(FUENTES))
    b.add_argument("--orientacion", choices=["landscape", "portrait", "squarish"])
    b.add_argument("--n", type=int, default=6)
    b.set_defaults(f=buscar)
    d = sub.add_parser("descargar")
    d.add_argument("ref")
    d.add_argument("--a", required=True, help="archivo de destino, p. ej. assets/mesa.jpg")
    d.set_defaults(f=descargar)
    a = ap.parse_args()
    if getattr(a, "n", 1) > 30:
        a.n = 30
    a.f(a)


if __name__ == "__main__":
    main()
