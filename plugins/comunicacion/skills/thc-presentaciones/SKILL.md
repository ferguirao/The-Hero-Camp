---
name: thc-presentaciones
description: "Cómo hacer presentaciones de formación y charlas de The Hero Camp (16:9) con el tema Slidev de Course-Builder, y materiales de sesión, documentos y otras piezas que no sean webs ni carruseles. Úsala con thc-estilos."
---

# Presentaciones y materiales · The Hero Camp

**Primero carga `thc-estilos` y lee `DESIGN.md` de la marca.** Colores, fuentes, escala, logo, garabatos y fotos salen de ahí; esta skill no tiene valores propios. Presentaciones, documentos y materiales de sesión van en el **registro editorial** de la marca: sin bordes ni sombras sólidas, esquinas rectas o de 16 px, mucho blanco (`guia/06-elementos-graficos.md`). Si algo de aquí o del tema de Slidev contradice a la marca, manda la marca (y avisa de la diferencia al entregar).

Las slides de formación se hacen con el tema de Slidev del repo Course-Builder (`ferguirao/Course-Builder`): `slides/tema/` (layouts y estilos) y las skills del repo `elegir-slide`, `maquetacion-thc`, `garabatos-thc`, `imagenes-thc` y `revisar-slides`.

El tema de Slidev todavía tiene valores propios que la marca no admite (kickers en DM Mono, rosa claro `#FDE6EE` para "problema", stickies girados, velos degradados). Mientras no se alinee, no los uses en piezas nuevas y, si el tema los pone por defecto, avisa al entregar.

## Presentaciones de formación y charlas (16:9)

**Cómo se hacen:** en Slidev, dentro de Course-Builder, con `theme: thc` (`canvasWidth: 980`). Si el repo no está en la sesión, añádelo antes de maquetar; no reconstruyas el tema a mano en HTML.

1. Plan slide a slide con `elegir-slide` (forma del contenido, recurso, layout, receta, garabato).
2. Maqueta con `maquetacion-thc`: layouts del tema (`portada`, `separador`, `mensaje`, `contenido`, `figura`, `caso`, `comparar`, `lado-foto`, `foto-mensaje`, `pregunta`, `cita`, `ponente`…) y la capa de patrones `p-*` de `slides/tema/styles/patrones.css`.
3. Exporta con `npm run exportar -- <ruta>/slides.md`, revisa hojas de contacto con `revisar-slides` y entrega el PDF.

**Charlas (fuera de los cursos):** van en `charlas/<nombre>/` con su propio `slides.md` (solo headmatter + `src:` a `secciones/N-bloque.md`), `style.css` de la charla, `components/` con un `.vue` por cada visual dibujado y `public/img/`. Las imágenes se ponen con `<Im f="archivo.png" />` (respeta la ruta base del build) y los logos de empresa con `<MarcaLogo nombre="…" />` (SVG de `logos/`) o el icono oficial como imagen.

**Cómo se trabaja con Fer una charla:**

- Fer itera slide a slide y manda notas "en feo" (número de slide + texto o captura). Procesa todos los mensajes aunque lleguen mientras trabajas.
- Los números de slide pueden desfasarse en uno cuando has insertado slides: identifica cada slide por su contenido (lista las slides con `@slidev/parser`) antes de tocarla.
- Si Fer da el texto literal, úsalo tal cual. Si das tú la vuelta al texto: frases que explican qué pasó o qué muestra el dato, nunca eslóganes.
- Todo lo que aportes tú (ejemplos, etiquetas, cifras, frases, imágenes que quitas o añades) se dice explícitamente al final de la respuesta.
- Tras cada cambio, exporta a PNG solo las slides tocadas (`slidev export --format png --range N`) y míralas antes de publicar: desbordes, solapes, títulos que parten una expresión (arréglalo con `<span class="nb">`).
- Se publica como artifact: `slidev build --base ./`, quitar `404.html` y `_redirects`, y subir solo lo que cambia respecto al build anterior. Un artifact admite como mucho 512 archivos: borra los assets de builds antiguos antes de subir el nuevo (nunca los del build que está en vivo).
- PDF cuando lo pidan: PNG de cada slide unidos en un PDF de imágenes, sin números de página.

### Charlas: patrones visuales probados (deck Voltron, nov 2026)

- **Sin marca THC en las slides de contenido:** se oculta el símbolo de arriba a la derecha y la cabecera vacía, y el contenido va centrado en vertical. Sin kicker gris en mono: el contexto lo da el logo.
- **Logo de la empresa del caso arriba a la izquierda, encima del título:** icono de app a 34 px con esquinas de 9 px, o wordmark a 24 px. Nunca en la esquina derecha ni con texto debajo.
- **Título de contenido en H2 (peso 400) con 700 solo en la expresión clave.** Slides de "solo una frase" a 2,6 rem peso 400, máximo 85 % de ancho.
- **Permanent Marker en rosa** para preguntas al público ("¿Es un caso para multiproducto?"), transiciones ("Veamos otro ejemplo") y anotaciones sobre un visual ("← ACCIÓN"). Siempre en MAYÚSCULAS. En lima o amarillo sobre fondo oscuro. Siempre recto; uno por slide.
- **Pasos de un método numerados en el título** con un círculo rosa y el número en Permanent Marker blanco (`.paso-n`). El subtítulo de la slide que abre el método dice cuántos pasos son.
- **Stickies** rectangulares `#FFF3B0` (el sticky de la marca), sombra suave mínima y rectos, para barreras, soluciones o ideas sueltas. Un hueco sin resolver es un sticky con "?" en rosa y más grande.
- **Caso en dos slides, problema → solución.** Problema: `lado-foto` con una captura real del producto, logo arriba a la izquierda, el problema en una frase y una pregunta en marker. Solución: un visual dibujado (pasos + una comparación antes/después con cifra), no una lista.
- **Visuales dibujados como componentes Vue**, uno por idea: loops con una bola que recorre el ciclo, árboles de crecimiento, journeys con una barra por producto sobre las etapas, comparaciones con monedas o fichas. Lo que el ponente cuenta en dos tiempos se revela con clicks (`$clicks` de `useSlideContext` y `clicks: N` en el frontmatter).
- **Cajas de dato**: el problema o el "antes" sobre gris sutil (con un manuscrito rosa si hace falta marcarlo), la solución sobre verde claro. Sin rosas claros ni otros colores fuera de la paleta.
- **Separadores** con un garabato de la librería de la marca (`ilustraciones/indice.json`) elegido por significado, en un color de marca.
- **Fotos personales del equipo** como polaroid pegada al tablón: marco blanco, cinta amarilla, recta, y el logo de la empresa como pegatina redonda.
- **Cierre:** foto a sangre en B/N con velo verde oscuro al 78 % (70–85 %, sin degradados) y el texto en blanco encima.
- **Logos reales siempre** (SVG oficial o icono de la app), no nombres escritos. Nada de fotos de personajes públicos descargadas de la web.

**Cómo se ven** (de `diseno-elegante.md`):

- Títulos de contenido en H2 (peso 400) con 700 solo en la parte clave. Los titulares grandes en 600, solo en portada, separadores, mensajes y preguntas.
- Mucho blanco. Elementos repetidos sobre gris sutil con esquinas de 16 px, sin bordes ni sombras.
- Jerarquía dentro de cada tarjeta: kicker H6 (DM Sans 600 en mayúsculas, gris oscuro) → título en 600 → texto en negro. Sin DM Mono: no es fuente de marca.
- Verde claro solo para un elemento activo o un fondo de pregunta; verde oscuro para mensajes y separadores; lima para separadores y cifras.
- Permanent Marker, siempre en MAYÚSCULAS y recto, en kicker de portada, preguntas, citas, callouts, números de paso y anotaciones sobre visuales (máx. 20 % de la slide, uno por slide). Si se cambian las `fonts` del headmatter, incluye `serif: Permanent Marker`, y carga la fuente en local (`@font-face` con el `.woff2`) para que el PDF no la pierda.
- Imágenes reales (capturas, logos, fotos) por slot (`::foto::`, `::pantalla::`, `::cuerpo::`); visuales dibujados cuando el contenido tiene forma.
- Historias, citas largas y fuentes de la persona ponente, en las notas del orador.

### Tipos de slide de la marca (piezas fuera de Slidev)

Para piezas sueltas que no salen de Slidev (una imagen suelta, una slide en Google Slides). Escala ×2 de la marca, pocos elementos por slide, mucho aire. Margen de 120 px a 1920 × 1080:

| Tipo | Cómo es |
| --- | --- |
| Portada | Fondo blanco o verde oscuro. Logo apilado arriba a la derecha (bicolor o verde oscuro sobre blanco; bicolor, lima o blanco sobre verde oscuro: `guia/07-logo.md`). Abajo a la izquierda, frase manuscrita ("SESIÓN ESTRATÉGICA:") y debajo el título en DM Sans 600 con el tamaño Display o H1 de la columna de slides de `guia/03-tipografia.md`, en una o dos líneas. Un garabato de flecha lima de la librería. |
| Sección | Fondo lima o verde oscuro (rosa, una vez por serie). Número y nombre de sección abajo a la izquierda, grande. Un garabato grande de la librería en la mitad derecha, en blanco o verde oscuro. |
| Idea | Una frase grande centrada, 90–110 px en 400, en verde oscuro sobre blanco o en blanco sobre verde oscuro. Una expresión en 700 (en lima sobre oscuro, con subrayado lima sobre claro). Nada más. |
| Contenido | Titular H2 arriba a la izquierda, 72 px en 400 con la expresión clave en 700. Debajo, el esquema o la imagen que lo explica. Si hay texto, como mucho tres bloques cortos. |
| Persona | Fondo verde oscuro. Foto en B/N a la derecha, con esquinas de 16 px o un marco dibujado lima. A la izquierda: frase manuscrita lima ("NOS ACOMPAÑARÁ"), nombre grande en blanco, cargo en blanco y una frase en gris medio. |
| Ejercicio | Fondo verde oscuro. "EJERCICIO:" manuscrito en lima y el nombre del ejercicio en blanco. Las instrucciones como stickies `#FFF3B0` rectos, una por sticky. |
| Cierre | Fondo verde oscuro, logo lima grande, una frase de despedida y el contacto. |

Reglas:

- Una idea por slide. Si un slide necesita más de tres bloques de texto, son dos slides.
- La frase manuscrita es Permanent Marker en MAYÚSCULAS y va encima del titular, nunca sola.
- Alterna fondos (blanco manda; verde oscuro para abrir, cerrar y los momentos clave; lima en separadores y cifras), nunca dos oscuros seguidos.
- Las fotos siguen `guia/09-fotografia.md` de la marca (estilo, tratamientos, los diez patrones de composición y sus proporciones por formato).
- Nada de chips, badges, degradados, sombras difuminadas, textos girados ni iconos decorativos de UI.

`plantillas/presentacion.html` tiene estos tipos maquetados a 1920 × 1080 solo con los tokens de la marca (lleva dentro una copia de `tokens.css`, del logo y de los garabatos; no la edites, se regenera con `scripts/sincronizar-plantillas.py`). Es un catálogo, no una secuencia: úsala solo para piezas sueltas, nunca para una presentación completa.

Si piden la presentación en otra herramienta (Google Slides, PowerPoint, un tipo de artifact de slides), aplica allí el registro editorial descrito arriba (títulos en 400 con la expresión en 700, cajas gris sutil, mucho blanco), con los hex de `tokens/tokens.json` y las fuentes de `fuentes/escritorio/`; no el registro expresivo de la web.

## Otros materiales

- **Fichas de ejercicio y plantillas para alumnos** (A4 o pantalla): fondo blanco, cabecera con "EJERCICIO:" manuscrito en rosa y título en DM Sans 600 verde oscuro, campos con líneas gris claro y etiquetas en H6 (600, mayúsculas). Logo verde oscuro pequeño abajo.
- **Documentos y propuestas**: fondo blanco, títulos en DM Sans 600 verde oscuro, texto en negro a 10,5–12 pt, un único acento lima en subrayados o separadores. Portada en verde oscuro con logo blanco o lima.
- **Posts de una sola imagen**: registro expresivo, mismas reglas que un slide de carrusel (ver `thc-carrusel-caso`), 1080 × 1350 o 1080 × 1080.
- **Webs, landings y emails**: usa la skill `thc-web`.

## Contenido

Las mismas reglas de escritura que en `thc-carrusel-caso`: titulares concretos, sin palabras huecas ni enumeraciones de tres por defecto, y nada inventado. Si aportas algo que no viene del material, dilo.