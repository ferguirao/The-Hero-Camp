# Resultados

Una fila por pasada. Las capturas no se guardan en el repositorio (pesan y cambian en cada pasada): súbelas donde el equipo las pueda ver y enlázalas en la última columna.

Las notas de B van en el orden de la rúbrica (B1 a B7); `n/a` donde el criterio no aplica.

| Fecha | Caso | Skills | Modelo generador | Juez | Fallos de A | B1–B7 | Veredicto | Capturas |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-06 | pres-personal | 1.5.0 | Sonnet | Opus (no a ciegas) | A12 (slide 2 casi vacía) | 3 · 2 · 3 · 2 · 2 · 3 · 2 | Suspende | — |
| 2026-12-06 | pres-personal | 1.5.0 | Opus | Opus (no a ciegas) | — | 3 · 3 · 3 · 3 · 3 · 3 · 2 | Suspende | — |
| 2026-12-06 | pres-formacion | 1.5.0 | Sonnet | Opus (no a ciegas) | — | 3 · 2 · 2 · 2 · 2 · 3 · 2 | Suspende | — |
| 2026-12-06 | pres-formacion | 1.5.0 | Opus | Opus (no a ciegas) | A10 (iconos de color en la slide 30) | 3 · 3 · 3 · 2 · 3 · 3 · 3 | Suspende | — |
| 2026-12-06 | pres-personal | 1.5.1 | Sonnet | Opus (no a ciegas) | — | 3 · 3 · 3 · 3 · 3 · 3 · 3 | Aprueba | — |
| 2026-12-06 | pres-personal | 1.5.1 | Opus | Opus (no a ciegas) | — | 3 · 3 · 3 · 3 · 3 · 3 · 3 | Aprueba | — |
| 2026-12-06 | pres-formacion | 1.5.1 | Sonnet | Opus (no a ciegas) | — | 3 · 3 · 3 · 2 · 3 · 3 · 3 | Suspende | — |
| 2026-12-06 | pres-formacion | 1.5.1 | Opus | Opus (no a ciegas) | — | 3 · 3 · 3 · 2 · 3 · 3 · 3 | Suspende | — |

### Notas de la pasada del 6 de diciembre de 2026

- **Qué cambió entre 1.5.0 y 1.5.1** en `thc-presentaciones`: carga proporcional de la referencia, qué hacer sin fotos, límite de texto por slide, tarjetas del tema con etiqueta en gris oscuro y texto en negro, y plantilla sin imágenes rotas.
- **Lo que mejoró:** las dos presentaciones personales pasan de suspender a aprobar con los dos modelos (sin huecos de foto, la cifra como protagonista, cinco recursos distintos en seis slides). En las formaciones mejora el ritmo (preguntas, frases a toda la slide, una cifra sobre lima).
- **Lo que no:** las formaciones siguen con demasiado texto pequeño en las slides de "cuándo sirve / cuándo no" y en las tarjetas (B4). Ninguna pieza llega al 4: sin fotos no se alcanza el peso visual de la charla Voltron.
- **Lectura de archivos:** la presentación personal con Sonnet pasó de unos 30 archivos y consultas a unos 14; en las formaciones no bajó (Opus pasó de unos 35 a unos 50).
- **Límites de esta pasada:** una generación por caso y modelo (hay ruido), juez del mismo modelo que uno de los generadores y sin ocultar la versión. En la segunda ronda, los generadores revisaron sus slides con el tema anterior por un fallo del montaje; las capturas juzgadas se reexportaron con el tema nuevo.
