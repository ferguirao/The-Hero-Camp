#!/usr/bin/env python3
"""Junta los SVG sueltos de una carpeta en un sprite: un <symbol> por archivo, con el mismo nombre (sin .svg).

Uso: python3 -I scripts/hacer-sprite.py CARPETA SALIDA.svg
Lo usa empaquetar.sh para que thc-estilos.zip quepa en el límite de 200 archivos de claude.ai.
Para sacar un SVG suelto de un sprite: marca/skills/thc-estilos/extraer-svg.py.
"""
import sys, re, pathlib
from xml.etree import ElementTree as ET

ET.register_namespace("", "http://www.w3.org/2000/svg")
NS = "{http://www.w3.org/2000/svg}"
carpeta, salida = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
raiz = ET.Element(f"{NS}svg", {"style": "display:none", "aria-hidden": "true"})
for f in sorted(carpeta.glob("*.svg")):
    svg = ET.parse(f).getroot()
    simbolo = ET.SubElement(raiz, f"{NS}symbol", {"id": f.stem})
    for atributo in ("viewBox", "fill", "fill-rule", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin"):
        if svg.get(atributo) is not None:
            simbolo.set(atributo, svg.get(atributo))
    if "color" in (svg.get("style") or ""):
        simbolo.set("style", svg.get("style"))
    simbolo.extend(list(svg))
salida.write_text(ET.tostring(raiz, encoding="unicode") + "\n")
print(f"{salida}: {len(raiz)} símbolos")
