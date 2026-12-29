#!/usr/bin/env python3
"""Suma los votos a ciegas. Uso: python3 -I evals/comparar/resumen.py CLAVE.json orden-1=votos.json orden-2=votos.json ...

Cada voto es un JSON con el formato de juez.md. Da, por pregunta, cuántas veces gana la versión nueva,
la actual o hay empate, y en cuántas parejas el jurado se puso de acuerdo.
"""
import collections, json, sys

PREG = ["marca", "idea", "recuerdo", "claridad", "recursos", "acabado", "elegida"]
clave = json.load(open(sys.argv[1]))
tot = {p: collections.Counter() for p in PREG}
por = collections.defaultdict(lambda: collections.defaultdict(list))
for arg in sys.argv[2:]:
    orden, f = arg.split("=")
    for pareja, v in json.load(open(f)).items():
        for p in PREG:
            q = clave[f"{orden}/{pareja}/{v[p]}"]["version"] if v[p] in ("X", "Y") else "empate"
            tot[p][q] += 1
            por[clave[f"{orden}/{pareja}/X"]["caso"]][p].append(q)
print(f"{'pregunta':10} nueva actual empate")
for p in PREG:
    print(f"{p:10} {tot[p]['nueva']:5} {tot[p]['actual']:6} {tot[p]['empate']:6}")
print("\nPor pareja, votos para la nueva:")
for c, d in por.items():
    print(f"  {c}: " + " · ".join(f"{p} {d[p].count('nueva')}/{len(d[p])}" for p in PREG))
