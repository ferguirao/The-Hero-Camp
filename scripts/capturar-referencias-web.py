#!/usr/bin/env python3
"""Captura las referencias de página y de sección de la web de The Hero Camp para thc-web.

Uso: compila the-hero-camp-website (npm run build), sírvelo (por ejemplo
`python3 -m http.server 8765` dentro de build/) y ejecuta:

    python3 -I scripts/capturar-referencias-web.py http://127.0.0.1:8765 RUTA/the-hero-camp-website

Escribe en plugins/comunicacion/skills/thc-web/referencias/{paginas,secciones}/.
Necesita Playwright (Chromium) y Pillow.
"""
import sys, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image

BASE = sys.argv[1].rstrip("/")
WEB = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
RAIZ = pathlib.Path(__file__).resolve().parent.parent / "plugins/comunicacion/skills/thc-web/referencias"
PAG, SEC = RAIZ / "paginas", RAIZ / "secciones"

PAGINAS = {  # nombre: ruta de la web o mockup de docs/diseno
    "inicio": "/", "curso": "/curso-digital-product-manager/", "empresas": "/empresas/",
    "quienes-somos": "/quienes-somos/", "contacto": "/contacto/", "blog": "/blog/",
    "articulo": "/que-es-un-product-manager/",
    "evento": "mockup:summit", "recurso": "mockup:recurso", "entrega": "mockup:entrega",
}
SECCIONES = {  # nombre: (página, selector CSS, alto máximo)
    "inicio-cabecera-y-franja": ("/", "body", 112),
    "inicio-hero-muro-retratos": ("/", "section.v2-hero", None),
    "inicio-oferta-tarjetas-oscuro": ("/", "#programas", None),
    "inicio-metodo-pasos-con-foto": ("/", "#metodo", None),
    "inicio-banda-cifras": ("/", "section.v2-cifras", None),
    "inicio-personas-carrusel": ("/", "#formadores", None),
    "inicio-casos-pestanas-cita": ("/", "#empresas", None),
    "inicio-eventos-tarjetas": ("/", "#eventos", None),
    "inicio-preguntas-acordeon": ("/", "#preguntas", None),
    "inicio-contacto-pestanas": ("/", "#contacto", None),
    "pie": ("/", "footer.v2-pie", None),
    "curso-hero-centrado": ("/curso-digital-product-manager/", "section.course-hero", None),
    "curso-subnavegacion": ("/curso-digital-product-manager/", "nav.course-nav", None),
    "curso-temario-con-precio-fijo": ("/curso-digital-product-manager/", "div.course-layout", 1400),
    "curso-formadores-pegatina": ("/curso-digital-product-manager/", "#formadores", None),
    "curso-como-entrenamos": ("/curso-digital-product-manager/", "#theherocamp", None),
    "curso-para-ti-no-para-ti": ("/curso-digital-product-manager/", "#para-ti", None),
    "curso-certificado": ("/curso-digital-product-manager/", "#certificado", None),
    "curso-resenas-oscuro": ("/curso-digital-product-manager/", "#reseñas", None),
    "curso-contacto": ("/curso-digital-product-manager/", "#contacto", None),
    "empresas-hero-video": ("/empresas/", "section.business-hero", None),
    "empresas-muro-logos": ("/empresas/", "div.brand-wall", None),
    "empresas-circulo-transformacion": ("/empresas/", "main > section.section:nth-of-type(2)", None),
    "empresas-servicios": ("/empresas/", "clip:main > section.section:nth-of-type(3)", None),
    "empresas-equipo-oscuro": ("/empresas/", "section.team-banner", None),
    "empresas-casos": ("/empresas/", "section.business-cases", None),
    "empresas-contacto": ("/empresas/", "#contacto", None),
    "blog-cabecera": ("/blog/", "section.blog-masthead", None),
    "blog-destacado": ("/blog/", "section.blog-featured-post", None),
    "blog-archivo": ("/blog/", "section.blog-archive", None),
    "quienes-somos-hero-foto-recortada": ("/quienes-somos/", "div.page-wide", 820),
}
# Se captura con reduced_motion para que la web muestre todo sin animaciones de entrada; la cabecera y la subnavegación fijas
# se dejan estáticas para que no tapen los recortes de sección.
SIN_FIJOS = "header, .v2-cab, nav.course-nav, .v2-barra { position: static !important; } a[href='#contenido'] { display: none !important; }"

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

def guardar(png, destino, ancho, alto_max=None):
    im = Image.open(png).convert("RGB")
    if alto_max: im = im.crop((0, 0, im.width, min(im.height, alto_max)))
    if im.width > ancho: im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
    im.save(destino, "JPEG", quality=72, optimize=True, progressive=True)

PAG.mkdir(parents=True, exist_ok=True); SEC.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for nombre, r in PAGINAS.items():
        if r.startswith("mockup:") and not WEB: continue
        for vista, (w, h, ancho) in {"escritorio": (1280, 800, 960), "movil": (390, 844, 390)}.items():
            pg = b.new_page(viewport={"width": w, "height": h}, reduced_motion="reduce"); preparar(pg, r)
            pg.screenshot(path="/tmp/_ref.png", full_page=True); pg.close()
            guardar("/tmp/_ref.png", PAG / f"{nombre}-{vista}.jpg", ancho)
    pg = b.new_page(viewport={"width": 1280, "height": 800}, reduced_motion="reduce"); actual = None
    for nombre, (r, sel, alto) in SECCIONES.items():
        if r != actual: preparar(pg, r); actual = r
        pg.add_style_tag(content=SIN_FIJOS)
        el = pg.locator(sel.removeprefix("clip:")).first
        if sel == "body":
            pg.screenshot(path="/tmp/_sec.png", clip={"x": 0, "y": 0, "width": 1280, "height": alto})
        elif sel.startswith("clip:"):  # secciones con scroll apilado: recorte de la página entera
            r = pg.locator(sel[5:]).first.evaluate("e => { const b = e.getBoundingClientRect(); return {x: 0, y: b.top + scrollY, width: 1280, height: b.height}; }")
            pg.screenshot(path="/tmp/_sec.png", full_page=True, clip=r)
        else:
            el.scroll_into_view_if_needed(); pg.evaluate("window.scrollBy(0, 200)"); pg.wait_for_timeout(1200)
            el.screenshot(path="/tmp/_sec.png")
        guardar("/tmp/_sec.png", SEC / f"{nombre}.jpg", 1280, None if sel == "body" else alto)
    pg.close(); b.close()
print("referencias en", RAIZ)
