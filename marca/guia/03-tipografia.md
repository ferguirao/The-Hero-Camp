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

Medida en el Figma (`referencias/02-tipografia-escala.jpg`, página 131 del PDF exportado). Es la escala de **web en escritorio** (Body M = 16 px). Móvil y slides se derivan de ella (abajo y en `05-formatos-y-layouts.md`); el interletrado y el interlineado de cada nivel están en la sección siguiente y no cambian con el tamaño.

| Estilo | Fuente | Web escritorio (Figma) | Móvil (≤ 760 px) | Slide 1920 (×2) | Peso | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| Display | DM Sans | 80 px | 44 px | 160 px | 600–700 | Solo el titular de portada (hero, portada de slide o de campaña). No está en la lámina del Figma: sale de sus portadas (160 px en slide) |
| H1 | DM Sans | 66 px | 40 px | 132 px | 600 | Un H1 por pieza |
| H2 | DM Sans | 40 px | 32 px | 80 px | 400 | Titular de sección; la expresión clave puede ir en 700 |
| H3 | DM Sans | 32 px | 26 px | 64 px | 600 | |
| H4 | DM Sans | 24 px | 22 px | 48 px | 600 | |
| H5 | DM Sans | 20 px | 18 px | 40 px | 600 | |
| H6 / etiqueta | DM Sans | 16 px | 14 px | 32 px | 600 | MAYÚSCULAS |
| Body L | DM Sans | 18 px | 18 px | 36 px | 400 | Entradillas |
| Body M | DM Sans | 16 px | 16 px | 32 px | 400 | Texto por defecto |
| Body S | DM Sans | 14 px | 14 px | 28 px | 400 | Texto secundario |
| Body XS | DM Sans | 12 px | 12 px | 24 px | 400 | Notas al pie, créditos. Nunca menos de 12 px |
| Botón L / M | DM Sans | 16 / 14 px | 16 / 14 px | — | 700 | |
| Overline | Permanent Marker | 18 px | 18 px | 36 px | 400 | El kicker manuscrito encima del titular, en MAYÚSCULAS |

**Móvil.** Solo bajan los titulares; el texto de lectura, los botones y el manuscrito se quedan igual (16 px es el mínimo cómodo en móvil y Body XS ya está en el suelo de 12). Los titulares bajan menos cuanto más pequeños son (H1 ×0,6, H3 ×0,8, H5 ×0,9) para que la jerarquía siga leyéndose en una pantalla de 375 px: un H1 de 66 px no cabe ni con dos palabras por línea. En código, los tokens `--texto-*` ya cambian a estos valores por debajo de 760 px (`tokens/tokens.css`); entre 760 px y escritorio se puede interpolar con `clamp(móvil, vw, escritorio)`.

**Slides.** Toda la escala ×2 sobre 1920 × 1080, el factor de `05-formatos-y-layouts.md`. Cuadra con las slides del Figma: portada a 160 px (Display), titulares de portada y separador a 104–140 px (entre H1 y Display), titulares de contenido a 80 px (H2), entradillas a 36 px (Body L) y cuerpo a 30–32 px (Body M).

## Interletrado e interlineado

Cada nivel tiene su interletrado (tracking, `letter-spacing`) y su interlineado (`line-height`). Se dan en **em** y **sin unidad**, así que valen igual al multiplicar la escala para slides, redes o papel: no hay que recalcularlos por formato. En Figma, el tracking en em × 100 es el porcentaje del panel de texto (−0.02em = −2 %); el interlineado sin unidad × 100, el porcentaje de *line height* (1.1 = 110 %).

La regla de fondo: **cuanto más grande el texto, más apretado** (tracking más negativo, interlineado más corto); el texto de lectura va a 0 y con aire; las mayúsculas pequeñas se abren.

Hay dos columnas porque hay dos registros (`06-elementos-graficos.md`). El **editorial** (slides, documentos, materiales de sesión) es el del Figma: titulares casi sin apretar y con algo más de aire. El **expresivo** (web, campañas, redes) aprieta más los titulares grandes en 700, como la portada de la web. El texto de lectura, el manuscrito y las etiquetas son iguales en los dos.

| Nivel | Tracking editorial | Tracking expresivo | Interlineado editorial | Interlineado expresivo |
| --- | --- | --- | --- | --- |
| Display (titular de portada: 80 px en web, 160 en slide) | −0.03em | −0.045em | 1.05 | 1.02 |
| H1 | −0.02em | −0.04em | 1.1 | 1.05 |
| H2 | −0.02em | −0.04em | 1.15 | 1.1 |
| H3 | −0.01em | −0.03em | 1.2 | 1.15 |
| H4 | −0.01em | −0.02em | 1.25 | 1.2 |
| H5 | 0 | −0.01em | 1.3 | 1.3 |
| Sub | El del titular al que acompaña | | El del titular | |
| H6 / etiqueta / kicker (MAYÚSCULAS) | +0.06em | +0.06em | 1.3 | 1.3 |
| Etiqueta ≤ 12 px (MAYÚSCULAS, pie de web, chips) | +0.08em | +0.08em | 1.3 | 1.3 |
| Cita destacada (DM Sans 400–500 grande) | −0.02em | −0.025em | 1.25 | 1.2 |
| Cifra grande (700, números tabulares) | −0.04em | −0.05em | 1 | 1 |
| Body L / Large text | 0 | 0 | 1.5 | 1.5 |
| Body M | 0 | 0 | 1.5 | 1.5 |
| Body S | 0 | 0 | 1.45 | 1.45 |
| Body XS / footnotes | 0 | 0 | 1.4 | 1.4 |
| Botón L / M | 0 | 0 | 1.2 | 1.2 |
| Permanent Marker (overline, callout, pegatina) | 0 (hasta +0.02em) | 0 (hasta +0.02em) | 1.1 | 1.1 |

Cómo aplicarla:

- **Texto de lectura grande.** En slides y redes el cuerpo sube a 30–40 px; ahí el interlineado baja a **1.35** (el Figma usa 1.3 en el cuerpo de sus slides a 30–36 px). Large text se queda en 1.5 porque son una o dos líneas.
- **Titular de varias líneas.** Con el interlineado de la tabla; si el titular lleva el sub debajo, van en el mismo bloque y con el mismo interlineado, sin margen entre ellos.
- **Permanent Marker en mayúsculas.** Nunca tracking negativo: las mayúsculas manuscritas se empastan. 0 por defecto (es lo que usa el Figma); +0.01em a +0.02em si va pequeño (18–24 px) o sobre fondo oscuro. Interlineado 1.1: como va en mayúsculas no tiene descendentes y aguanta apretado; si un acento ocupa dos líneas, revisa antes si sobra texto.
- **Etiquetas en mayúsculas** (H6, kicker, chips, rótulos del pie): siempre abiertas, nunca a 0. Cuanto más pequeñas, más tracking.
- **Cifras.** Interlineado 1 porque van solas en su línea; con `font-variant-numeric: tabular-nums`.
- **Botones** de una línea: interlineado 1.2 (o 1 si el alto lo da el relleno).
- **Lo que no se hace:** tracking positivo en minúsculas, tracking negativo en texto de lectura o en Permanent Marker, interlineado por debajo de 1 en texto de varias líneas, o "a ojo" fuera de esta tabla.

De dónde salen los valores: el Figma (medido en el PDF exportado) pone el cuerpo a tracking 0, los titulares de sus slides entre 0 y −0.02em con interlineado 1.1–1.2, el Large text a 1.5, el cuerpo de las slides a 1.3, la cita a 1.25 y la prueba de DM Sans en display a unos −0.045em; la web (`the-hero-camp-website`, portada) usa −0.045 / −0.04 / −0.03em en H1 / H2 / H3 en 700 con interlineado 1.04 / 1.08 / 1.15, cuerpo a 1.45–1.55 (aquí se fija en 1.5), etiquetas a +0.06–0.09em y el manuscrito a +0.01em. Tokens: `--tracking-*` e `--interlinea-*` en `tokens/tokens.css` (la clase `.registro-expresivo` cambia a la columna expresiva).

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
- Interletrado e interlineado por nivel y registro: tabla de "Interletrado e interlineado". Titulares apretados, texto de lectura a 0, mayúsculas abiertas, Permanent Marker nunca en negativo.
- Destaca **una** expresión por titular: en 700 si el titular va en 400, o con el subrayado lima (`06-elementos-graficos.md`).
- Líneas de texto de 45–75 caracteres. Sin justificar.
- Alineación a la izquierda por defecto; centrado solo en titulares cortos y piezas simétricas (portadas de redes, citas).
- Cursiva de DM Sans solo para títulos de libros o términos en otro idioma, no para enfatizar.
- Números tabulares (`font-variant-numeric: tabular-nums`) en cifras y tablas.
