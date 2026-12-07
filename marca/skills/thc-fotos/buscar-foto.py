#!/usr/bin/env python3
"""Elige y copia fotos del banco de The Hero Camp para una pieza.

Sin red ni claves: las fotos están en fotos/ y el índice en indice.json, junto a este archivo.

  python3 buscar-foto.py temas
  python3 buscar-foto.py buscar --uso foto-mensaje --orientacion horizontal
  python3 buscar-foto.py buscar --tema ia --tono oscuro
  python3 buscar-foto.py buscar --texto "brújula mapa"
  python3 buscar-foto.py buscar --uso lado-foto --sin-caras --con-avisos
  python3 buscar-foto.py usar bosque-8836271 --a img/

Usos: hero-web, portada, tarjeta-web, lado-foto, foto-mensaje (foto de fondo con velo
y texto encima), separador, pausa, cierre, fondo-textura. --destacadas: las mejores.
"""
import argparse, json, shutil, sys, unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
USOS = ["hero-web", "portada", "tarjeta-web", "lado-foto", "foto-mensaje", "separador", "pausa", "cierre", "fondo-textura"]


def normal(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def cargar():
    return json.loads((AQUI / "indice.json").read_text(encoding="utf-8"))


def texto_de(f):
    return normal(" ".join([f["nombre"], f["tema"], f["escena"], " ".join(f.get("tags", [])), f.get("para", "")]))


def imprimir(f, avisos):
    marca = ("  [CARAS]" if f.get("caras") else "") + ("  [DESTACADA]" if f.get("destacada") else "") + ("  [REVISAR]" if f.get("revisar") else "")
    print(f"{f['nombre']:36} {f['orientacion']:10} {f['tono']:7} usos: {', '.join(f['usos'])}{marca}")
    print(f"{'':36} {f['escena']} · personas: {f['personas']}")
    if avisos:
        for a in f["avisos"]:
            print(f"{'':36} ! {a}")


def temas(a):
    from collections import Counter
    c = Counter(f["tema"] for f in cargar())
    for t, n in sorted(c.items()):
        print(f"{t:14} {n}")


def buscar(a):
    fotos = cargar()
    if a.uso:
        fotos = [f for f in fotos if a.uso in f["usos"]]
    if a.tema:
        fotos = [f for f in fotos if f["tema"] == normal(a.tema)]
    if a.orientacion:
        fotos = [f for f in fotos if f["orientacion"] == a.orientacion]
    if a.tono:
        fotos = [f for f in fotos if f["tono"] == a.tono]
    if a.destacadas:
        fotos = [f for f in fotos if f.get("destacada")]
    if a.sin_caras:
        fotos = [f for f in fotos if not f.get("caras")]
    if a.sin_personas:
        fotos = [f for f in fotos if f["personas"] == "no"]
    if a.texto:
        q = normal(a.texto).split()
        fotos = [f for f in fotos if any(t in texto_de(f) for t in q)]
        fotos.sort(key=lambda f: -sum(t in texto_de(f) for t in q))
    fotos.sort(key=lambda f: bool(f.get("caras")))  # sin caras primero (decisión 35)
    if not fotos:
        sys.exit("Ninguna foto del banco encaja con ese filtro. Prueba otro uso o tema, o deja la pieza sin foto: no inventes una.")
    for f in fotos:
        imprimir(f, a.con_avisos)
    print(f"\n{len(fotos)} fotos. Mira la imagen antes de elegir (fotos/NOMBRE.jpg).")


def usar(a):
    f = next((x for x in cargar() if x["nombre"] == a.nombre), None)
    if not f:
        sys.exit(f"No existe «{a.nombre}». Búscala con: buscar --texto …")
    dest = Path(a.a)
    if dest.suffix.lower() in (".jpg", ".jpeg"):
        dest.parent.mkdir(parents=True, exist_ok=True)
    else:
        dest.mkdir(parents=True, exist_ok=True)
        dest = dest / Path(f["archivo"]).name
    shutil.copy2(AQUI / f["archivo"], dest)
    print(f"Copiada: {dest} ({f['ancho']} × {f['alto']} px)")
    if f.get("revisar"):
        print("AVISO: está marcada para revisar. Dilo en la entrega.")
    for av in f["avisos"]:
        print(f"AVISO: {av}")


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
s = p.add_subparsers(dest="cmd", required=True)
s.add_parser("temas").set_defaults(func=temas)
b = s.add_parser("buscar")
b.add_argument("--uso", choices=USOS)
b.add_argument("--tema")
b.add_argument("--orientacion", choices=["horizontal", "vertical", "cuadrada"])
b.add_argument("--tono", choices=["claro", "medio", "oscuro", "cálido"])
b.add_argument("--texto", help="palabras de la escena, el tema o las etiquetas")
b.add_argument("--sin-personas", action="store_true")
b.add_argument("--destacadas", action="store_true")
b.add_argument("--sin-caras", action="store_true", help="solo fotos en las que no se ven caras")
b.add_argument("--con-avisos", action="store_true")
b.set_defaults(func=buscar)
u = s.add_parser("usar")
u.add_argument("nombre")
u.add_argument("--a", required=True, help="carpeta o ruta .jpg de destino")
u.set_defaults(func=usar)
a = p.parse_args()
a.func(a)
