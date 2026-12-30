#!/usr/bin/env python3
"""Cuánto se parecen entre sí las páginas de un grupo (0 = nada, 100 = misma estructura).

Uso: python3 -I evals/comparar/parecido.py MEDIDAS.json grupo1=a,b,c grupo2=d,e,f
Compara la secuencia de bandas (fondo, columnas, tamaño del titular, rótulo manuscrito,
centrado, foto y alto) con distancia de edición. Mide composición, no calidad.
"""
import itertools, json, sys

PESO = {"fondo": 2, "cols": 2, "titular": 2, "rotulo": 1, "centrado": 1, "foto": 1, "alto": 1}

def distinto(a, b):
    return sum(p for k, p in PESO.items() if a[k] != b[k]) / sum(PESO.values())

def parecido(x, y):
    n, m = len(x), len(y)
    d = [[max(i, j) if not (i and j) else 0 for j in range(m + 1)] for i in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            d[i][j] = min(d[i-1][j] + 1, d[i][j-1] + 1, d[i-1][j-1] + distinto(x[i-1], y[j-1]))
    return round(100 * (1 - d[n][m] / max(n, m, 1)))

if __name__ == "__main__":
    med = json.load(open(sys.argv[1]))
    for g in sys.argv[2:]:
        nombre, ids = g.split("=")
        pares = {f"{a}~{b}": parecido(med[a]["bandas"], med[b]["bandas"]) for a, b in itertools.combinations(ids.split(","), 2)}
        print(nombre, "media", round(sum(pares.values()) / len(pares)), pares)
