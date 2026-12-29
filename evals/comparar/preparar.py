#!/usr/bin/env python3
"""Prepara la comparación a ciegas: copia las capturas de cada pareja como X e Y, sin decir qué versión es cada una.

Uso: python3 -I evals/comparar/preparar.py CAPTURAS SALIDA caso=PIEZA_ACTUAL,PIEZA_NUEVA ...
Crea SALIDA/orden-1 y SALIDA/orden-2 (los lados cambiados, para anular el sesgo de posición)
y guarda la clave fuera, en SALIDA-clave.json. Quien juzga no debe ver la clave.
"""
import json, pathlib, random, shutil, sys

cap, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
clave, rnd = {}, random.SystemRandom()
parejas = [p.split("=") for p in sys.argv[3:]]
rnd.shuffle(parejas)
for i, (caso, ids) in enumerate(parejas, 1):
    lados = [("actual", ids.split(",")[0]), ("nueva", ids.split(",")[1])]
    rnd.shuffle(lados)
    for orden in (1, 2):
        d = out / f"orden-{orden}" / f"pareja-{i}"
        d.mkdir(parents=True, exist_ok=True)
        for lado, (version, pieza) in zip("XY", lados if orden == 1 else lados[::-1]):
            clave[f"orden-{orden}/pareja-{i}/{lado}"] = {"version": version, "pieza": pieza, "caso": caso}
            for v in ("pantalla1", "escritorio", "movil"):
                shutil.copy(cap / f"{pieza}-{v}.png", d / f"{lado}-{v}.png")
json.dump(clave, open(f"{out}-clave.json", "w"), indent=1, ensure_ascii=False)
