#!/usr/bin/env python3
"""Busca entrenadores de The Hero Camp y copia su retrato a una pieza.

  python3 buscar-entrenador.py buscar "david sanjuan"   # por nombre, sin importar tildes ni mayúsculas
  python3 buscar-entrenador.py lista                     # todos
  python3 buscar-entrenador.py usar david-sanjuan --a ruta/de/la/pieza/img/

No necesita red ni claves: todo está en indice.json y fotos/, junto a este archivo.
"""
import argparse, json, shutil, sys, unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def normal(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def cargar():
    return json.loads((AQUI / "indice.json").read_text(encoding="utf-8"))["entrenadores"]


def linea(e):
    cargo = f"{e['rol']} · {e['empresa']}"
    aviso = "" if e["cargo_confirmado"] else "  [cargo por confirmar]"
    foto = f"{e['retrato']}, {e['resolucion']}" if e["retrato"] else "SIN RETRATO"
    return f"{e['id']:32} {e['nombre']} — {cargo}{aviso}  ({foto})"


def buscar(a):
    q = normal(a.texto).split()
    hits = [e for e in cargar() if all(t in normal(e["nombre"]) for t in q)]
    if not hits:
        sys.exit(f"No hay ningún entrenador que coincida con «{a.texto}». No lo inventes: pregunta a quien hace el encargo.")
    for e in hits:
        print(linea(e))


def lista(a):
    for e in cargar():
        print(linea(e))


def usar(a):
    e = next((x for x in cargar() if x["id"] == a.id), None)
    if not e:
        sys.exit(f"No existe el id «{a.id}». Búscalo con: buscar NOMBRE")
    print(f"Nombre: {e['nombre']}")
    print(f"Cargo: {e['rol']} · {e['empresa']}")
    if not e["cargo_confirmado"]:
        print(f"AVISO: cargo sin confirmar ({e['verificacion']}). Dilo en la entrega para que lo revisen antes de publicar.")
    if not e["retrato"]:
        print("AVISO: no hay retrato. Deja el hueco marcado y pídelo; no uses otra foto en su lugar.")
        return
    dest = Path(a.a)
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copy2(AQUI / e["retrato"], dest / Path(e["retrato"]).name)
    w, h = e["retrato_px"]
    print(f"Retrato copiado: {dest / Path(e['retrato']).name} ({w} × {h} px, resolución {e['resolucion']})")
    if e["resolucion"] == "miniatura":
        print("AVISO: solo miniatura. Úsalo como avatar pequeño y pide el original si la pieza se publica.")
    elif e["resolucion"] == "media":
        print("AVISO: resolución media. Vale para tarjetas, fichas y fotos de apoyo en slides; no a sangre.")
    for av in e.get("avisos_retrato", []):
        print(f"AVISO: {av}")


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
s = p.add_subparsers(dest="cmd", required=True)
b = s.add_parser("buscar"); b.add_argument("texto"); b.set_defaults(f=buscar)
s.add_parser("lista").set_defaults(f=lista)
u = s.add_parser("usar"); u.add_argument("id"); u.add_argument("--a", required=True, help="carpeta de destino"); u.set_defaults(f=usar)
a = p.parse_args()
a.f(a)
