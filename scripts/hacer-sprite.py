#!/usr/bin/env python3
"""Junta los SVG sueltos de una carpeta en un sprite (un <symbol> por archivo).

Lo usa empaquetar.sh para que thc-estilos.zip quede por debajo del límite de
archivos de claude.ai. Cada símbolo se llama como el archivo sin .svg; los
atributos de la raíz que <symbol> no admite se guardan como data-svg-* para
que marca/skills/thc-estilos/extraer-svg.py reconstruya el SVG original.

Uso: hacer-sprite.py <carpeta-con-svg> <sprite-salida.svg>
"""
import pathlib
import re
import sys

RAIZ = re.compile(r"<svg\b([^>]*)>(.*)</svg>\s*$", re.S)
ATRIB = re.compile(r'([\w:-]+)="([^"]*)"')
EN_SIMBOLO = {"viewBox", "fill"}  # se quedan en <symbol>; el resto, en data-svg-*


def simbolo(ruta):
    nombre = ruta.stem
    texto = ruta.read_text(encoding="utf-8")
    m = RAIZ.search(texto)
    if not m:
        sys.exit(f"{ruta}: no tiene una raíz <svg> reconocible")
    atributos, interior = ATRIB.findall(m.group(1)), m.group(2).strip()
    # Los id internos deben ser únicos en todo el sprite: se prefijan con el nombre.
    ids = set(re.findall(r'\bid="([^"]+)"', interior))
    for i in ids:
        nuevo = f"{nombre}--{i}"
        interior = interior.replace(f'id="{i}"', f'id="{nuevo}"')
        interior = interior.replace(f"url(#{i})", f"url(#{nuevo})")
        interior = interior.replace(f'href="#{i}"', f'href="#{nuevo}"')
    partes = [f'id="{nombre}"']
    for k, v in atributos:
        if k == "xmlns":
            continue
        partes.append(f'{k}="{v}"' if k in EN_SIMBOLO else f'data-svg-{k}="{v}"')
    return f'<symbol {" ".join(partes)}>{interior}</symbol>'


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    carpeta, salida = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    archivos = sorted(carpeta.glob("*.svg"))
    if not archivos:
        sys.exit(f"{carpeta}: no hay SVG")
    cuerpo = "\n".join(simbolo(a) for a in archivos)
    salida.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" style="display:none">\n'
        f"<!-- {len(archivos)} símbolos de {carpeta.name}/. Uno suelto: python3 extraer-svg.py <este-archivo> <nombre> -->\n"
        f"{cuerpo}\n</svg>\n",
        encoding="utf-8",
    )
    print(f"{salida}: {len(archivos)} símbolos")


if __name__ == "__main__":
    main()
