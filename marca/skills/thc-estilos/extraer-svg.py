#!/usr/bin/env python3
"""Saca un SVG suelto de un sprite de la marca (iconos/light.svg, iconos/regular.svg,
ilustraciones/principal.svg), tal como era el archivo original.

En el .zip de thc-estilos los iconos y los garabatos principales van agrupados en
sprites para no pasar del límite de archivos de claude.ai. En el repositorio
siguen sueltos (iconos/light/<nombre>.svg, ilustraciones/<nombre>.svg).

Uso:
  python3 extraer-svg.py <sprite.svg> --lista          nombres disponibles
  python3 extraer-svg.py <sprite.svg> <nombre>         SVG por la salida estándar
  python3 extraer-svg.py <sprite.svg> <nombre> <salida.svg>
"""
import re
import sys

SIMBOLO = r'<symbol id="{}"([^>]*)>(.*?)</symbol>'


def extraer(texto, nombre):
    m = re.search(SIMBOLO.format(re.escape(nombre)), texto, re.S)
    if not m:
        return None
    atributos = re.findall(r'([\w:-]+)="([^"]*)"', m.group(1))
    partes = ['xmlns="http://www.w3.org/2000/svg"']
    for k, v in atributos:
        partes.append(f'{k[9:] if k.startswith("data-svg-") else k}="{v}"')
    interior = m.group(2).replace(f"{nombre}--", "")
    return f'<svg {" ".join(partes)}>{interior}</svg>\n'


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    texto = open(sys.argv[1], encoding="utf-8").read()
    if sys.argv[2] == "--lista":
        print("\n".join(re.findall(r'<symbol id="([^"]+)"', texto)))
        return
    svg = extraer(texto, sys.argv[2])
    if svg is None:
        sys.exit(f"No hay ningún símbolo '{sys.argv[2]}' en {sys.argv[1]}. Prueba --lista.")
    if len(sys.argv) > 3:
        open(sys.argv[3], "w", encoding="utf-8").write(svg)
    else:
        sys.stdout.write(svg)


if __name__ == "__main__":
    main()
