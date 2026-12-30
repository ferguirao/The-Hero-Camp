# Resultados

Comparaciones de versiones a ciegas: [29 dic 2026, «primero la idea»](2026-12-29-idea-primero/README.md), [«idea y nivel»](2026-12-29-nivel/README.md), [«referencias primero»](2026-12-29-referencias/README.md), [«modelos vistos»](2026-12-29-modelos/README.md), [«la web real»](2026-12-29-web-real/README.md) y [30 dic, «catálogo»](2026-12-30-catalogo/README.md).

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
| 2026-12-06 | web-cuenta-atras | 1.4.0 | Sonnet | Opus (no a ciegas) | — | 4 · 3 · 3 · 3 · n/a · 3 · 3 | Aprueba | — |
| 2026-12-06 | web-cuenta-atras | 1.4.0 | Opus | Opus (no a ciegas) | — | 4 · 3 · 3 · 3 · n/a · 3 · 3 | Aprueba | — |
| 2026-12-06 | web-cuenta-atras | 1.5.1 | Sonnet | Opus (no a ciegas) | — | 3 · 3 · 3 · 3 · n/a · 3 · 3 | Aprueba | — |
| 2026-12-06 | web-cuenta-atras | 1.5.1 | Opus | Opus (no a ciegas) | — | 2 · 3 · 3 · 2 · n/a · 3 · 3 | Suspende | — |
| 2026-12-06 | web-landing-curso | 1.4.0 | Sonnet | Opus (no a ciegas) | — | 3 · 2 · 3 · 3 · 3 · 2 · 3 | Suspende | — |
| 2026-12-06 | web-landing-curso | 1.4.0 | Opus | Opus (no a ciegas) | — | 3 · 2 · 3 · 3 · 3 · 3 · 3 | Suspende | — |
| 2026-12-06 | web-landing-curso | 1.5.1 | Sonnet | Opus (no a ciegas) | — | 3 · 3 · 3 · 3 · 3 · 3 · 3 | Aprueba | — |
| 2026-12-06 | web-landing-curso | 1.5.1 | Opus | Opus (no a ciegas) | — | 3 · 3 · 3 · 3 · 3 · 3 · 3 | Aprueba | — |
| 2026-12-06 | web-cuenta-atras | 1.5.1 (camino B corregido) | Sonnet | Opus (no a ciegas) | — | 3 · 3 · 3 · 3 · n/a · 3 · 3 | Aprueba | — |
| 2026-12-06 | web-cuenta-atras | 1.5.1 (camino B corregido) | Opus | Opus (no a ciegas) | — | 4 · 3 · 3 · 3 · n/a · 3 · 3 | Aprueba | — |

### Notas de la pasada del 6 de diciembre de 2026

- **Qué cambió entre 1.5.0 y 1.5.1** en `thc-presentaciones`: carga proporcional de la referencia, qué hacer sin fotos, límite de texto por slide, tarjetas del tema con etiqueta en gris oscuro y texto en negro, y plantilla sin imágenes rotas.
- **Lo que mejoró:** las dos presentaciones personales pasan de suspender a aprobar con los dos modelos (sin huecos de foto, la cifra como protagonista, cinco recursos distintos en seis slides). En las formaciones mejora el ritmo (preguntas, frases a toda la slide, una cifra sobre lima).
- **Lo que no:** las formaciones siguen con demasiado texto pequeño en las slides de "cuándo sirve / cuándo no" y en las tarjetas (B4). Ninguna pieza llega al 4: sin fotos no se alcanza el peso visual de la charla Voltron.
- **Lectura de archivos:** la presentación personal con Sonnet pasó de unos 30 archivos y consultas a unos 14; en las formaciones no bajó (Opus pasó de unos 35 a unos 50).
- **Límites de esta pasada:** una generación por caso y modelo (hay ruido), juez del mismo modelo que uno de los generadores y sin ocultar la versión. En la segunda ronda, los generadores revisaron sus slides con el tema anterior por un fallo del montaje; las capturas juzgadas se reexportaron con el tema nuevo.

### Notas de `thc-web` (1.4.0 frente a 1.5.1)

- **`web-cuenta-atras`:** el fallo esperado (una landing de doce secciones) no salió con la skill anterior: con 1.4.0 los dos modelos hicieron una sola pantalla, con hero blanco, manuscrito rosa, subrayado lima, la cuenta atrás en la banda lima y el formulario sobre verde claro, y se reconocen más como THC. Con 1.5.1 las dos van enteras sobre verde oscuro, con menos trazo humano; la de Opus deja vacía la mitad derecha en escritorio. El camino B no mejora este caso y la frase "puede ir entera sobre verde oscuro" empuja a una composición más plana.
- **`web-landing-curso`:** con 1.4.0 los dos modelos rellenan una banda de cifras sin datos ("1&1", "0 años de experiencia previa") y Sonnet pone un eslogan en el pie. Con 1.5.1 quitan las secciones sin material y no rellenan nada; las páginas son más cortas y siguen la estructura de la referencia `curso`.
- **Camino B corregido** (fondos por bandas y trazo humano, sin "entera sobre verde oscuro"): las dos cuentas atrás vuelven a reconocerse como THC (hero blanco con manuscrito rosa y subrayado lima, cifras en la banda lima, formulario sobre verde claro, garabato) y aprueban con los dos modelos. Quedan al nivel de la skill anterior, no por encima: en este caso la skill anterior ya funcionaba.
