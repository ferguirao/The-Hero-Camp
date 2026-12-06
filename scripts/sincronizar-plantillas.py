#!/usr/bin/env python3
"""Copia la marca dentro de las plantillas de las skills de aplicación.

Las plantillas HTML de plugins/*/skills/*/plantillas/ tienen que funcionar solas
(se abren, se copian o se exportan a PNG fuera del repo), así que no pueden enlazar
a marca/. En su lugar llevan bloques marcados que este script rellena con el
contenido actual de marca/:

  /* >>> marca:tokens/tokens.css */ ... /* <<< marca */            (dentro de <style>)
  <!-- >>> marca:ilustraciones/flecha-con-rizo.svg class="x" --> ... <!-- <<< marca -->
  <!-- >>> marca:logos/svg/simbolo-currentcolor.svg class="x" --> ... <!-- <<< marca -->

En los SVG se quitan width, height y style (el tamaño y el color los pone el CSS de
la plantilla con la clase indicada; el color, con `color`).

Los temas de Slidev de las skills (plugins/*/skills/*/tema/) reciben lo mismo:
  - el bloque de tokens en sus styles/*.css,
  - una copia de las fuentes web de la marca en tema/fuentes/,
  - tema/ilustraciones.svg, un sprite con todos los SVG de marca/ilustraciones/ (un <symbol> por
    archivo; id = ruta sin .svg: "constelacion", "linea/sol", "contorno/corona", "confeti/…").

Uso: python3 scripts/sincronizar-plantillas.py           (reescribe)
     python3 scripts/sincronizar-plantillas.py --check   (falla si algo no está al día)
"""
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
MARCA = RAIZ / "marca"

CSS = re.compile(r"(/\* >>> marca:(?P<ruta>[^ *]+) \*/\n).*?(/\* <<< marca \*/)", re.S)
HTML = re.compile(r'(<!-- >>> marca:(?P<ruta>\S+\.svg)(?P<attrs>[^>]*?) -->).*?(<!-- <<< marca -->)', re.S)


def leer(ruta):
    archivo = (MARCA / ruta).resolve()
    if MARCA not in archivo.parents:
        sys.exit(f"ruta fuera de marca/: {ruta}")
    return archivo.read_text(encoding="utf-8")


def svg(ruta, attrs):
    texto = leer(ruta).strip()
    texto = re.sub(r"<\?xml[^>]*>\s*", "", texto)
    apertura = re.match(r"<svg\b[^>]*>", texto).group(0)
    nueva = re.sub(r'\s(width|height|style|role|aria-label)="[^"]*"', "", apertura)
    nueva = nueva[:-1].rstrip() + ' aria-hidden="true"' + attrs + ">"
    texto = texto.replace(apertura, nueva, 1)
    texto = re.sub(r"<title>.*?</title>\s*", "", texto, flags=re.S)
    return re.sub(r"\n\s*", " ", texto)


def sincronizar(texto):
    texto = CSS.sub(lambda m: m.group(1) + leer(m.group("ruta")).strip() + "\n" + m.group(3), texto)
    texto = HTML.sub(lambda m: m.group(1) + svg(m.group("ruta"), m.group("attrs")) + m.group(4), texto)
    return texto


FUENTES = ["dm-sans-400.woff2", "dm-sans-500.woff2", "dm-sans-600.woff2", "dm-sans-700.woff2", "permanent-marker-400.woff2"]


def sprite_ilustraciones():
    from xml.etree import ElementTree as ET
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    ns = "{http://www.w3.org/2000/svg}"
    carpeta = MARCA / "ilustraciones"
    raiz = ET.Element(f"{ns}svg", {"style": "display:none", "aria-hidden": "true"})
    for f in sorted(carpeta.rglob("*.svg")):
        if f.name.startswith("_"):
            continue
        svg = ET.parse(f).getroot()
        simbolo = ET.SubElement(raiz, f"{ns}symbol", {"id": f.relative_to(carpeta).with_suffix("").as_posix()})
        for atributo in ("viewBox", "fill", "fill-rule", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin"):
            if svg.get(atributo) is not None:
                simbolo.set(atributo, svg.get(atributo))
        simbolo.extend(list(svg))
    return (ET.tostring(raiz, encoding="unicode") + "\n").encode()


def temas(comprobar):
    """Devuelve los archivos de los temas de Slidev que no están al día (y los reescribe si no es --check)."""
    desfasados = []
    sprite = None
    for tema in sorted(RAIZ.glob("plugins/*/skills/*/tema")):
        esperados = {}
        for css in sorted((tema / "styles").glob("*.css")):
            actual = css.read_text(encoding="utf-8")
            esperados[css] = (actual, sincronizar(actual))
        for nombre in FUENTES:
            destino = tema / "fuentes" / nombre
            esperados[destino] = (destino.read_bytes() if destino.exists() else None, (MARCA / "fuentes" / "web" / nombre).read_bytes())
        sprite = sprite or sprite_ilustraciones()
        destino = tema / "ilustraciones.svg"
        esperados[destino] = (destino.read_bytes() if destino.exists() else None, sprite)
        for ruta, (actual, nuevo) in esperados.items():
            if actual != nuevo:
                desfasados.append(ruta.relative_to(RAIZ))
                if not comprobar:
                    ruta.parent.mkdir(parents=True, exist_ok=True)
                    (ruta.write_text if isinstance(nuevo, str) else ruta.write_bytes)(nuevo)
    return desfasados


def main():
    comprobar = "--check" in sys.argv
    desfasadas = temas(comprobar)
    for plantilla in sorted(RAIZ.glob("plugins/*/skills/*/plantillas/*.html")):
        actual = plantilla.read_text(encoding="utf-8")
        nuevo = sincronizar(actual)
        if nuevo != actual:
            desfasadas.append(plantilla.relative_to(RAIZ))
            if not comprobar:
                plantilla.write_text(nuevo, encoding="utf-8")
    for p in desfasadas:
        print(("desfasada: " if comprobar else "actualizada: ") + str(p))
    if comprobar and desfasadas:
        sys.exit(1)


if __name__ == "__main__":
    main()
