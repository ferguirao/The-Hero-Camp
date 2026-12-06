#!/usr/bin/env python3
"""Saca un SVG suelto de un sprite de la marca (iconos/light.svg, iconos/regular.svg, ilustraciones/principal.svg).

Uso:
  python3 extraer-svg.py SPRITE.svg NOMBRE SALIDA.svg   # extrae el símbolo NOMBRE
  python3 extraer-svg.py SPRITE.svg --lista             # lista los nombres
"""
import sys
from xml.etree import ElementTree as ET

ET.register_namespace("", "http://www.w3.org/2000/svg")
NS = "{http://www.w3.org/2000/svg}"
sprite = ET.parse(sys.argv[1]).getroot()
simbolos = {s.get("id"): s for s in sprite.iter(f"{NS}symbol")}
if len(sys.argv) > 2 and sys.argv[2] == "--lista":
    print("\n".join(sorted(simbolos))); sys.exit()
if len(sys.argv) < 4 or sys.argv[2] not in simbolos:
    sys.exit(f"Uso: extraer-svg.py SPRITE.svg NOMBRE SALIDA.svg (o --lista). Nombres: {len(simbolos)}")
s = simbolos[sys.argv[2]]
svg = ET.Element(f"{NS}svg", {k: v for k, v in s.attrib.items() if k != "id"})
svg.extend(list(s))
ET.ElementTree(svg).write(sys.argv[3], encoding="unicode")
print(sys.argv[3])
