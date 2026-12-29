# 29 de diciembre de 2026 · Cuarta ronda: «modelos vistos»

Cambio probado: [`../../propuestas/modelos-vistos.patch`](../../propuestas/modelos-vistos.patch), sobre la 0.7.2. Toca `thc-web` y el método común de `thc-estilos`. `thc-presentaciones` no cambia.

Qué añade a `thc-web`:

- Tres páginas de THC terminadas, con su código, para partir de ellas: ficha de programa, una sola pantalla y campaña. Sus capturas están en [`../../propuestas/modelos-vistos/`](../../propuestas/modelos-vistos/).
- La web nueva de THC, legible. La skill ya llevaba sus capturas, pero enteras: 7000 px de alto que al abrirse se quedan en unos 300 de ancho. Ahora van partidas en trozos.
- `referencias/externas.md`: landings de fuera miradas en pantalla, con lo que se toma de cada una.
- El `SKILL.md` ordena el trabajo: referencias, textos, partir del modelo, comprobar y comparar.

Las piezas salen de sesiones limpias que solo tienen el encargo y la skill. Nadie las retoca.

| Pieza | Encargo | Modelo | Resultado |
| --- | --- | --- | --- |
| 25 | Programa | Opus | Descartada al revisarla: la portada era una palabra ampliada y no enseñaba el programa |
| 28 | Programa | Sonnet | Descartada: la portada era un esquema abstracto. Se corrigió la skill |
| 29 | Programa, skill corregida | Opus | Va a la votación |
| 30 | Programa, skill corregida | Sonnet | Mismo nivel de portada que la 29; una foto recortada que no dice nada |
| 26 | Cuenta atrás | Opus | Va a la votación. Hecha antes de la corrección, que solo afecta a fichas |
| 27 | Campaña | Opus | Va a la votación. Hecha antes de la corrección, que solo afecta a fichas |

Medidas: marca 8 de 8 en 26, 28, 29 y 30, y 7 de 8 en 25 y 27, por fotos que `medir.js` no reconoce como del banco (se guardaron recortadas o con otro nombre).

Enfrente van la pieza 02 (programa, la que se eligió en la tercera ronda), la 12 (cuenta atrás, versión actual) y la 07 (campaña, versión actual).

**Límites.** Las páginas modelo y los encargos los ha hecho la misma mano y cubren los mismos tres tipos de página, así que esta ronda mide lo que da la skill cuando hay modelo. Falta probar un tipo sin modelo. Entre dos fichas se eligió la mejor.

**Para aplicarla** hace falta, además del parche: copiar las capturas a `thc-web/referencias/modelos/` y hacer que `scripts/capturar-referencias-web.py` parta las capturas largas (`inicio`, `curso`, `empresas`, `blog`) en trozos de 960 × 1250.

No se votó: la sustituye la quinta ronda (`../2026-12-29-web-real/`), que parte del código de la web.
