#!/usr/bin/env python3
"""Busca fotos de banco en Unsplash para una pieza de THC.

Solo con la biblioteca estándar de Python. Necesita una clave de acceso gratuita
(Access Key de una app de https://unsplash.com/developers) en la variable de
entorno UNSPLASH_ACCESS_KEY. La clave no se guarda en el repo ni en la skill.

Uso:
  python3 buscar-foto.py buscar "pizarra con notas adhesivas" --orientacion landscape --n 6
  python3 buscar-foto.py registrar URL_DE_DESCARGA   # al elegir una foto, ver abajo

`buscar` imprime una lista JSON con, por foto: id, descripcion, autor,
atribucion (el texto de crédito), enlace_autor y enlace_foto (con utm, para el
crédito), url (la imagen, para enlazarla directamente) y descarga.

Condiciones de Unsplash que la skill respeta:
  - Se enlaza la imagen directamente (hotlinking): no se descarga ni se aloja.
    La url conserva el parámetro ixid; solo se le añaden ancho, calidad y formato.
  - Al usar de verdad una foto en la pieza, se llama a `registrar` con su campo
    `descarga`. Es solo un contador: no sirve para mostrar la imagen.
  - La pieza lleva el crédito al fotógrafo y a Unsplash.
  - Modo demo: 50 peticiones por hora; las imágenes no cuentan.

Códigos de salida: 0 bien; 2 falta la clave; 3 sin red o bloqueada; 4 la API
respondió con un error.
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

API = os.environ.get("UNSPLASH_API_URL", "https://api.unsplash.com").rstrip("/")
UTM = {"utm_source": "the_hero_camp", "utm_medium": "referral"}


def clave():
    k = os.environ.get("UNSPLASH_ACCESS_KEY", "").strip()
    if not k:
        _salir(2, "Falta UNSPLASH_ACCESS_KEY. Crea una app gratuita en https://unsplash.com/developers y copia su Access Key.")
    return k


def _salir(codigo, mensaje):
    print(mensaje, file=sys.stderr)
    sys.exit(codigo)


def pedir(url):
    req = urllib.request.Request(
        url,
        headers={"Authorization": f"Client-ID {clave()}", "Accept-Version": "v1"},
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as e:
        _salir(4, f"Unsplash respondió {e.code}: {e.reason}")
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        _salir(3, f"No se puede alcanzar Unsplash ({e}). Sin red o bloqueada desde aquí.")


def con_utm(enlace):
    if not enlace:
        return enlace
    p = urllib.parse.urlsplit(enlace)
    q = dict(urllib.parse.parse_qsl(p.query))
    q.update(UTM)
    return urllib.parse.urlunsplit(p._replace(query=urllib.parse.urlencode(q)))


def url_imagen(raw, ancho):
    """Añade tamaño a la URL base conservando el ixid y el resto de parámetros."""
    p = urllib.parse.urlsplit(raw)
    q = dict(urllib.parse.parse_qsl(p.query))
    q.update({"w": str(ancho), "q": "80", "fm": "jpg"})
    return urllib.parse.urlunsplit(p._replace(query=urllib.parse.urlencode(q)))


def buscar(args):
    params = {"query": args.consulta, "per_page": args.n, "content_filter": "high"}
    if args.orientacion:
        params["orientation"] = args.orientacion
    datos = pedir(f"{API}/search/photos?{urllib.parse.urlencode(params)}")
    salida = []
    for f in datos.get("results", []):
        autor = (f.get("user") or {}).get("name") or "autor desconocido"
        salida.append({
            "id": f.get("id"),
            "descripcion": f.get("alt_description") or f.get("description") or "",
            "autor": autor,
            "atribucion": f"Foto de {autor} en Unsplash",
            "enlace_autor": con_utm(((f.get("user") or {}).get("links") or {}).get("html")),
            "enlace_foto": con_utm((f.get("links") or {}).get("html")),
            "url": url_imagen((f.get("urls") or {})["raw"], args.ancho),
            "ancho": f.get("width"),
            "alto": f.get("height"),
            "color": f.get("color"),
            "descarga": (f.get("links") or {}).get("download_location"),
        })
    if not salida:
        _salir(0, "Sin resultados: prueba con otra consulta, más concreta y en inglés.")
    json.dump(salida, sys.stdout, ensure_ascii=False, indent=2)
    print()


def registrar(args):
    pedir(args.descarga)
    print("Descarga registrada.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="orden", required=True)
    b = sub.add_parser("buscar", help="busca fotos")
    b.add_argument("consulta")
    b.add_argument("--orientacion", choices=["landscape", "portrait", "squarish"])
    b.add_argument("--n", type=int, default=6, help="cuántas (máx. 30)")
    b.add_argument("--ancho", type=int, default=1600, help="ancho en px de la url devuelta")
    b.set_defaults(f=buscar)
    r = sub.add_parser("registrar", help="cuenta la descarga de una foto elegida")
    r.add_argument("descarga", help="el campo `descarga` de la foto")
    r.set_defaults(f=registrar)
    a = ap.parse_args()
    if getattr(a, "n", 1) > 30:
        a.n = 30
    a.f(a)


if __name__ == "__main__":
    main()
