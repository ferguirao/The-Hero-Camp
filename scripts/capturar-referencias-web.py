#!/usr/bin/env python3
"""Captura las referencias de página de la web de The Hero Camp para thc-web.

Uso: compila the-hero-camp-website (npm run build), sírvelo (por ejemplo
`python3 -m http.server 8765` dentro de build/) y ejecuta:

    python3 -I scripts/capturar-referencias-web.py http://127.0.0.1:8765 RUTA/the-hero-camp-website

Escribe en plugins/comunicacion/skills/thc-web/referencias/paginas/.
Necesita Playwright (Chromium) y Pillow.
"""
import sys, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image

BASE = sys.argv[1].rstrip("/")
WEB = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
RAIZ = pathlib.Path(__file__).resolve().parent.parent / "plugins/comunicacion/skills/thc-web/referencias"
PAG = RAIZ / "paginas"

PAGINAS = {  # nombre: ruta de la web o mockup de docs/diseno
    "inicio": "/", "curso": "/curso-digital-product-manager/", "empresas": "/empresas/",
    "quienes-somos": "/quienes-somos/", "contacto": "/contacto/", "blog": "/blog/",
    "articulo": "/que-es-un-product-manager/",
    "evento": "mockup:summit", "recurso": "mockup:recurso", "entrega": "mockup:entrega",
}
PARTIDAS = {"inicio", "curso", "empresas", "blog"}  # en escritorio se parten: enteras no se leen
ALTO = 1250

def url(r):
    if r.startswith("mockup:"):
        return (WEB / f"docs/diseno/mockup-{r[7:]}.html").as_uri()
    return BASE + r

def preparar(pg, r):
    pg.goto(url(r)); pg.wait_for_timeout(500)
    h = pg.evaluate("document.body.scrollHeight")
    for y in range(0, h + 400, 300):
        pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(150)
    pg.wait_for_timeout(800); pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)

def guardar(png, base, ancho, partir):
    """Guarda base.jpg o, si se parte, base-1.jpg, base-2.jpg… Quita antes las que hubiera."""
    im = Image.open(png).convert("RGB")
    if im.width > ancho: im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
    for viejo in [PAG / f"{base}.jpg", *PAG.glob(f"{base}-[0-9].jpg")]: viejo.unlink(missing_ok=True)
    trozos = [(f"{base}-{i + 1}", y) for i, y in enumerate(range(0, im.height, ALTO))] if partir else [(base, 0)]
    for nombre, y in trozos:
        im.crop((0, y, im.width, min(im.height, y + ALTO) if partir else im.height)).save(PAG / f"{nombre}.jpg", "JPEG", quality=72, optimize=True, progressive=True)

PAG.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for nombre, r in PAGINAS.items():
        if r.startswith("mockup:") and not WEB: continue
        for vista, (w, h, ancho) in {"escritorio": (1280, 800, 960), "movil": (390, 844, 390)}.items():
            pg = b.new_page(viewport={"width": w, "height": h}, reduced_motion="reduce"); preparar(pg, r)
            pg.screenshot(path="/tmp/_ref.png", full_page=True); pg.close()
            guardar("/tmp/_ref.png", f"{nombre}-{vista}", ancho, vista == "escritorio" and nombre in PARTIDAS)
    b.close()
print("referencias en", RAIZ)
