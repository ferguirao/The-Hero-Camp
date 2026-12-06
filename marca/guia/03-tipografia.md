# 3. Tipografía

> Fuente: Figma, sección "02. Tipografía" (`referencias/02-*`). Archivos en `fuentes/`.

La combinación busca aportar criterio, reforzar la profesionalidad y equilibrar lo técnico con lo humano.

## Las dos fuentes

| Fuente | Papel | Uso | Archivos |
| --- | --- | --- | --- |
| **DM Sans** | Principal. Rigor, legibilidad, estructura digital sólida | Títulos, subtítulos, texto, enlaces, etiquetas, botones. Todo lo que no sea manuscrito | `fuentes/escritorio/DMSans[opsz,wght].ttf` (variable, con cursiva aparte), `fuentes/web/dm-sans-*.woff2` |
| **Permanent Marker** | Acento. Dinámica y auténtica; el trazo humano | Callouts: comentarios, tips, citas cortas, preguntas de reflexión, kickers manuscritos, pegatinas | `fuentes/escritorio/PermanentMarker-Regular.ttf`, `fuentes/web/permanent-marker-400.woff2` |

Las dos son libres (OFL y Apache 2.0, licencias en `fuentes/`) y están en Google Fonts. Montserrat se probó en el rebranding y se descartó: no la uses.

## Reglas de Permanent Marker

Es lo que más se estropea por abuso.

- **Textos cortos:** unos 30 caracteres como mucho. Nunca un párrafo.
- **Superficie:** en slides, no más del 20 % de la slide. En creatividades de redes puede tener más protagonismo si la imagen gira en torno a un texto llamativo, pero sigue siendo corto.
- **Siempre recto.** Ningún texto se gira ni se pone en oblicuo: ni el manuscrito, ni las pegatinas, ni las etiquetas. Lo que se puede girar son los garabatos.
- **Una vez por bloque:** una por slide, por sección de una web o por tarjeta destacada. Si hay dos manuscritos compitiendo, sobra uno.
- **Tamaño mínimo:** 18 px en pantalla (14 pt impreso). Nunca para texto legal, datos ni instrucciones.
- **Color:** rosa sobre claro, solo a partir de 24 px (por debajo no llega a 4,5:1; ver `02-color.md`); lima o amarillo sobre verde oscuro; verde oscuro sobre lima o verde claro.
- **Siempre en mayúsculas** ("¿Y AHORA QUÉ?", "¡APÚNTATE YA!"). En código, escríbelo normal y aplica `text-transform: uppercase` (la clase `.acento` de `tokens/tokens.css` ya lo hace); en Figma, Canva o PowerPoint, actívalo en el panel de texto o teclea en mayúsculas.

## Escala

Del Figma (`referencias/02-tipografia-escala.jpg`). Los px son para web con Body M = 16 px; para slides, redes o papel se multiplica (ver `05-formatos-y-layouts.md`).

| Estilo | Fuente | Tamaño base | Peso | Interlínea | Notas |
| --- | --- | --- | --- | --- | --- |
| H1 | DM Sans | 48 px | 600 | 1.1 | Un H1 por pieza |
| H2 | DM Sans | 36 px | 400 | 1.15 | Titular de sección; la expresión clave puede ir en 700 |
| H3 | DM Sans | 28 px | 600 | 1.2 | |
| H4 | DM Sans | 24 px | 600 | 1.25 | |
| H5 | DM Sans | 18 px | 600 | 1.3 | |
| H6 / etiqueta | DM Sans | 14 px | 600 | 1.3 | MAYÚSCULAS, tracking +0.06em |
| Body L | DM Sans | 18 px | 400 | 1.5 | Entradillas |
| Body M | DM Sans | 16 px | 400 | 1.5 | Texto por defecto |
| Body S | DM Sans | 14 px | 400 | 1.45 | Texto secundario |
| Body XS | DM Sans | 12 px | 400 | 1.4 | Notas al pie, créditos. Nunca menos |
| Botón L / M | DM Sans | 18 / 16 px | 700 | 1.2 | |
| Overline | Permanent Marker | 18 px | 400 | 1.2 | El kicker manuscrito encima del titular |

### Niveles de una composición

Las piezas del Figma (slides, portadas) se leen en estos niveles; su color depende del fondo (`02-color.md`):

| Nivel | Estilo | Sobre claro | Sobre verde oscuro | Sobre verde claro |
| --- | --- | --- | --- | --- |
| Kicker | H6 o Overline | gris oscuro / rosa (solo ≥ 24 px; la Overline de 18 px va en verde oscuro) | gris medio / lima | gris oscuro / verde oscuro |
| Headline | H1–H2 | verde oscuro | blanco | verde oscuro |
| Sub | Mismo tamaño que el titular, en 400 | verde oscuro | blanco | verde oscuro |
| Large text | Body L ampliado | negro | blanco | negro |
| Body | Body M | negro | blanco | negro |
| Callout | Permanent Marker | rosa (≥ 24 px) | lima | verde oscuro |
| Footnotes | Body XS | gris oscuro | gris medio | gris oscuro |

## Cuándo usar cada estilo

Lámina con la jerarquía aplicada en blanco/gris sutil, verde oscuro y verde claro: [`ejemplos/jerarquia-tipografica.png`](../ejemplos/jerarquia-tipografica.png).

| Necesitas… | Usa | No uses |
| --- | --- | --- |
| Decir de qué va la pieza | **Headline** (H1 en portadas, H2 en secciones), DM Sans 600, verde oscuro o blanco | Permanent Marker, mayúsculas |
| Completar o matizar el titular | **Sub**: continúa el titular con el mismo tamaño y color, en 400. El contraste lo da el peso, no el color | Otro titular en negrita; gris para el sub |
| Situar al lector (sección, tipo de pieza, fecha) | **Kicker**: H6 en mayúsculas, gris oscuro / gris medio | Un manuscrito si ya hay otro en la pieza |
| Dar voz humana: una pregunta, un "¡apúntate!", un comentario al margen | **Callout / Overline**: Permanent Marker, ≤ 30 caracteres, rosa / lima / verde oscuro según fondo | Para datos, instrucciones o más de una línea |
| Explicar | **Body M** (Body L para entradillas o slides) | Gris medio, tamaños bajo 12 px |
| Resaltar una expresión dentro de un titular | **700** si el titular va en 400, o **subrayado lima** | Color lima sobre claro, cursiva, mayúsculas |
| Un número que tiene que impactar | **DM Sans 700** grande, números tabulares | Permanent Marker |
| Créditos, fuentes, letra pequeña | **Body XS**, gris oscuro (claro) o gris medio (oscuro) | Menos de 12 px |
| Un botón o llamada a la acción | **Botón** L/M en 700 con flecha → | Mayúsculas, emojis |

### Cuánto Permanent Marker

| Pieza | Manuscritos |
| --- | --- |
| Slide, post, tarjeta | 1 |
| Sección de una web | 1 (el kicker) |
| Portada de campaña o creatividad de redes con texto llamativo | Puede ser el protagonista, siempre corto |
| Documento de texto | 0–1 por página |

## Reglas generales

- Titulares en minúscula normal (*sentence case*), nunca TODO MAYÚSCULAS salvo H6/etiquetas y los acentos en Permanent Marker.
- Tracking ligeramente negativo en titulares (−0.02em); en display muy grande (≥ 64 px) se puede apretar hasta −0.04em.
- Destaca **una** expresión por titular: en 700 si el titular va en 400, o con el subrayado lima (`06-elementos-graficos.md`).
- Líneas de texto de 45–75 caracteres. Sin justificar.
- Alineación a la izquierda por defecto; centrado solo en titulares cortos y piezas simétricas (portadas de redes, citas).
- Cursiva de DM Sans solo para títulos de libros o términos en otro idioma, no para enfatizar.
- Números tabulares (`font-variant-numeric: tabular-nums`) en cifras y tablas.
