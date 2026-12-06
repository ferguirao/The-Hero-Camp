#!/usr/bin/env python3
"""Falla si una skill de plugins/ lleva colores hex propios en su texto.

Regla de AGENTS.md: ningún valor de marca fuera de marca/. Las skills remiten a
thc-estilos y a marca/; las plantillas HTML, el tema Slidev y la referencia de
Voltron reciben o conservan sus valores por otras vías y no se revisan aquí.
Se revisan los SKILL.md y las guías en Markdown (guia/, referencias/README.md).

Excepción documentada (decisión 20): el amarillo pálido del sticky, #FFF3B0.

Uso: python3 -I scripts/comprobar-hex.py
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
HEX = re.compile(r"#(?:[0-9A-Fa-f]{8}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b")
PERMITIDOS = {"#fff3b0"}

ficheros = sorted(
    list(RAIZ.glob("plugins/*/skills/*/SKILL.md"))
    + list(RAIZ.glob("plugins/*/skills/*/guia/*.md"))
    + list(RAIZ.glob("plugins/*/skills/*/referencias/README.md"))
)

fallos = []
for f in ficheros:
    for n, linea in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        for m in HEX.finditer(linea):
            if m.group(0).lower() not in PERMITIDOS:
                fallos.append(f"{f.relative_to(RAIZ)}:{n}: {m.group(0)}")

if fallos:
    print("Colores hex fuera de marca/ (usa tokens o remite a thc-estilos):")
    print("\n".join(fallos))
    sys.exit(1)
print(f"OK: {len(ficheros)} ficheros sin hex propios")
