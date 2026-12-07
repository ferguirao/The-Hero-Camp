---
name: thc-presentaciones
description: "Cómo hacer presentaciones de formación y charlas de The Hero Camp (16:9) en Slidev con el tema thc, que viene dentro de la skill junto con una plantilla de charla y el deck de referencia; y materiales de sesión, documentos y otras piezas que no sean webs ni carruseles. Úsala con thc-estilos."
---

# Presentaciones y materiales · The Hero Camp

**Primero carga `thc-estilos` y lee `DESIGN.md` de la marca.** Colores, fuentes, escala, logo, garabatos y fotos salen de ahí; esta skill no tiene valores propios. Presentaciones, documentos y materiales de sesión van en el **registro editorial** de la marca: sin bordes ni sombras sólidas, esquinas rectas o de 16 px, mucho blanco (`guia/06-elementos-graficos.md`). Si algo de aquí, del tema o de la referencia contradice a la marca, manda la marca (y avisa de la diferencia al entregar).

**Todo lo necesario está en esta carpeta.** No hace falta ningún otro repositorio:

| Carpeta | Qué es |
| --- | --- |
| `referencia/` | **La referencia absoluta**: la charla «Cómo y cuándo construir un producto de productos» (88 slides). Hojas de contacto, slides clave, cómo está ordenada, qué recurso usa cada slide, su frontmatter y su HTML, y sus estilos. Empieza siempre por `referencia/README.md` |
| `tema/` | El tema de Slidev `thc`: layouts, componentes (`Logo`, `Garabato`, `LogoHerramienta`), estilos base y capa de patrones `p-*`, fuentes de la marca en local e ilustraciones de la marca en `tema/ilustraciones.svg`. `tema/muestra.md` y `tema/muestra-patrones.md` enseñan cada layout y patrón |
| `plantilla-charla/` | El punto de partida de un deck: `package.json`, `slides.md` (headmatter + secciones), `style.css`, `patrones-charla.css` (los patrones de la referencia, limpios) y tres secciones de ejemplo |
| `guia/` | Cómo decidir y construir: `elegir-slide.md` (plan slide a slide y reglas de diversidad), `maquetacion.md` (cada layout y sus trampas), `diseno-elegante.md` (recetas y patrones a evitar), `garabatos.md`, `patrones-contenido.md` y `revisar.md` (bucle visual y lista de comprobación) |
| `plantillas/presentacion.html` | Tipos de slide maquetados en HTML a 1920 × 1080, solo para piezas sueltas fuera de Slidev |

## Presentaciones de formación y charlas (16:9)

### 1. Mira la referencia, lo justo para el encargo

Lee siempre de `referencia/README.md` las secciones «Cómo está ordenado el contenido» y «Cómo se ve: los recursos y dónde están». El resto, según el tamaño del encargo:

| Encargo | Qué abres |
| --- | --- |
| Hasta 10 slides (una presentación personal, una apertura, unas pocas slides sueltas) | `referencia/hojas/hoja-1.jpg` (la apertura de la charla) y, de la tabla de recursos, solo las slides de los recursos que vayas a usar |
| Una charla o formación completa | Las ocho hojas (`hoja-1.jpg` … `hoja-8.jpg`) y la tabla «Las 88 slides» del README |

Para ver cómo se construyó una slide concreta: su imagen en `referencia/slides/NNN.jpg` si está, y su frontmatter y su HTML en `referencia/secciones/`. **No abras esos archivos enteros** (algunos pasan de 100 KB): busca la slide y lee solo sus líneas, por ejemplo `grep -n "diapositiva 37 ·" referencia/secciones/*.md` y unas 8 líneas desde ahí. Lo mismo con `referencia/estilos-charla.css` y `estilos-slides.css`: busca la clase o el componente con `grep`.

### 2. Esqueleto y plan

1. **Esqueleto**: bloques con su pregunta de entrada, y en cada bloque títulos que afirman. Fíjate en la tabla «Cómo está ordenado el contenido» de la referencia. Pásalo a aprobación si la persona está.
2. **Plan slide a slide** con `guia/elegir-slide.md`: forma del contenido, recurso, layout y patrón, receta, garabato. Comprueba la diversidad y el ritmo.

### 3. Monta el proyecto

En una carpeta de trabajo nueva (fuera de la skill):

```bash
cp -R <skill>/plantilla-charla/. mi-charla/
cp -R <skill>/tema mi-charla/tema          # el package.json apunta a ./tema
cd mi-charla && npm install
```

- `slides.md` lleva solo el headmatter y un `src:` por sección (`secciones/N-bloque.md`). El primer `src:` va en el headmatter para no generar una slide vacía.
- Fotos y capturas en `public/img/` y en las slides con `/img/archivo.jpg`. Visuales dibujados como componentes Vue en `components/` (uno por idea; ejemplos de cómo se hicieron en `referencia/estilos-slides.css`).
- Estilos propios de la charla en `style.css`, debajo del `@import` de `patrones-charla.css`. Sin hex sueltos: variables `--thc-*`.

### 4. Maqueta

Con `guia/maquetacion.md` y `guia/diseno-elegante.md`: layouts del tema (`portada`, `separador`, `mensaje`, `pregunta`, `contenido`, `figura`, `caso`, `comparar`, `lado-foto`, `foto-mensaje`, `cita`, `ponente`, `pasos`…), capa `p-*` y clases de `patrones-charla.css` (`lista-simple`, `lista-num`, `cajas-dato`, `stickies`, `a-sangre`, `final-foto`, `cierre-sobrio`, `paso-n`, `marker`…). Garabatos con `guia/garabatos.md` (`garabato:` en el frontmatter o `<Garabato nombre="…" />`; nombres en `marca/ilustraciones/indice.json`, las de línea como `linea/sol`).

**Densidad.** Una slide de contenido lleva poco texto en pantalla: el título y, como mucho, unas 30 palabras más; lo que el ponente cuenta va a las notas del orador. Si para que quepa hay que bajar el texto de cuerpo por debajo de la escala de la marca, son dos slides. Un grupo de tarjetas no es la solución por defecto: si tres slides seguidas acaban en tarjetas grises, cambia el recurso de alguna (cifra grande, visual dibujado, frase sola, pregunta).

**Sin fotos.** Lo normal es que el material no traiga fotos, y la referencia se apoya mucho en ellas. Sin foto:

- Muchas slides de la referencia que en las hojas parecen imagen están hechas en HTML y SVG: solo 31 de las 88 llevan foto o captura. La columna «Imagen» de la tabla de `referencia/README.md` dice cuáles se pueden copiar sin material; empieza por esas.
- **Fotos de ambiente o concepto: primero el banco de la marca.** Para separadores, pausas, `lado-foto` o `foto-mensaje` de una idea (no de una persona ni de una sesión de THC), elige del banco con `buscar-foto.py banco --uso pausa` de `thc-estilos` (sin red ni clave; respeta los `avisos` y no uses las marcadas `revisar` sin decírselo a la persona) y copia la elegida con `usar NOMBRE --a public/img/nombre.jpg`, que apunta el crédito en `ORIGEN.md`. Si ninguna encaja y hay red y clave (`PEXELS_API_KEY` o `PIXABAY_KEY`), `buscar` y `descargar` (condiciones en `guia/09-fotografia.md`); en B/N y con velo verde oscuro al 78 % si lleva texto. Una slide final (o las notas) con el crédito `Foto de NOMBRE en Pexels`. Si una slide presenta a quien da la sesión u otro entrenador de THC, nombre, cargo y retrato salen de `thc-entrenadores` (`buscar-entrenador.py`). Una foto de banco no es retrato, ni el ponente, ni un cliente, ni «la sesión».
- No dejes huecos grises de foto en la entrega. Una slide que pedía foto y no puede llevar una de banco (ninguna del banco encaja, o porque es de personas) cambia de composición, y la foto se pide al entregar.
- Persona sin retrato: el nombre como titular grande y su recorrido como visual (una línea de tiempo, una cifra de su historia), no un `lado-foto` vacío.
- Las pausas de ritmo que en la referencia son fotos a sangre se hacen, si hay foto de banco de ambiente, a sangre con velo; si no, con una frase o una cifra a toda la slide sobre verde oscuro, lima o verde claro, o con una ilustración de línea grande de la marca en portada, separador o cierre.
- Las fotos de `marca/fotografia/` no se usan en piezas nuevas (`marca/guia/decisiones.md`, punto 14).

### 5. Revisa y entrega

- `npm run png` (exporta cada slide a PNG en `exportacion-png/`), monta hojas de contacto y revisa con `guia/revisar.md`. Compáralas con las hojas de la referencia: mismo aire, mismo ritmo, misma jerarquía.
- PDF: `npm run exportar` (deja `exportacion.pdf`).
- Web para compartir: `npm run build` (`slidev build --base ./`) y publica la carpeta `dist/` como artifact; quita `404.html` y `_redirects`. Un artifact admite como mucho 512 archivos.
- Si `slidev build` falla por el minificador, entrega el PDF y dilo.

**Cuando quien pide la charla itera contigo:**

- Suele ir slide a slide, con notas rápidas (número de slide + texto o captura). Procesa todos los mensajes aunque lleguen mientras trabajas.
- Los números de slide pueden desfasarse en uno cuando has insertado slides: identifica cada slide por su contenido antes de tocarla.
- Si te da el texto literal, úsalo tal cual. Si das tú la vuelta al texto: frases que explican qué pasó o qué muestra el dato, nunca eslóganes.
- Todo lo que aportes tú (ejemplos, etiquetas, cifras, frases, imágenes que quitas o añades) se dice explícitamente al final de la respuesta.
- Tras cada cambio, exporta a PNG solo las slides tocadas (`npx slidev export slides.md --format png --range N`) y míralas antes de publicar: desbordes, solapes, títulos que parten una expresión (arréglalo con `<span class="nb">`).
- PDF cuando lo pidan: PNG de cada slide unidos en un PDF de imágenes, sin números de página.

### Lo esencial del estilo de la referencia

El detalle y las recetas están en `guia/diseno-elegante.md` y en la tabla de recursos de `referencia/README.md`. Lo que no puede faltar:

- **Títulos de contenido en H2 (peso 400) con 700 solo en la expresión clave.** Los titulares grandes, en 600, solo en portada, separadores, mensajes y preguntas. Slides de "solo una frase" a 2,6 rem peso 400, máximo 85 % de ancho.
- **Sin marca THC en las slides de contenido:** se oculta el símbolo de arriba a la derecha y la cabecera vacía, y el contenido va centrado en vertical. El contexto lo da el logo de la empresa del caso, arriba a la izquierda y encima del título (icono de app a 34 px con esquinas de 9 px, o wordmark a 24 px), nunca en la esquina derecha ni con texto debajo. Logos reales siempre (SVG oficial o icono de la app), no nombres escritos.
- **Mucho blanco.** Elementos repetidos sobre gris sutil con esquinas de 16 px, sin bordes ni sombras. Dentro de cada tarjeta: kicker H6 (DM Sans 600 en mayúsculas, gris oscuro) → título en 600 → texto en negro.
- **Color con trabajo:** verde claro solo para un elemento activo (con borde lima de 2 px, como la slide 44 de la referencia) o un fondo de pregunta; verde oscuro para mensajes y separadores; lima para separadores y cifras. Cajas de dato: el problema o el "antes" sobre gris sutil, la solución sobre verde claro. Ningún color fuera de la paleta.
- **Permanent Marker** en MAYÚSCULAS, recto y uno por slide (máx. 20 % de la slide): en rosa sobre claro para preguntas al público, transiciones y anotaciones sobre un visual; en lima o amarillo sobre oscuro. Si se cambian las `fonts` del headmatter, incluye `serif: Permanent Marker` (el tema ya carga las fuentes en local).
- **Métodos numerados en el título** con un círculo rosa y el número en Permanent Marker blanco (`.paso-n`). La slide que abre el método dice cuántos pasos son.
- **Stickies** rectangulares con el amarillo pálido del sticky, rectos, para barreras, soluciones o ideas sueltas. Un hueco sin resolver es un sticky con "?" en rosa y más grande.
- **Caso en dos slides, problema → solución.** Problema: `lado-foto` con una captura real del producto, el problema en una frase y una pregunta en marker. Solución: un visual dibujado (pasos + antes/después con cifra), no una lista.
- **Visuales dibujados como componentes Vue**, uno por idea (loops, árboles, journeys, comparaciones), cuando el contenido tiene forma; imágenes reales por slot (`::foto::`, `::pantalla::`, `::cuerpo::`) en el resto. Lo que se cuenta en dos tiempos se revela con clicks (`$clicks` de `useSlideContext` y `clicks: N` en el frontmatter).
- **Separadores** con un garabato de la librería de la marca elegido por significado. **Cierre:** foto a sangre en B/N con velo verde oscuro al 78 % (70–85 %, sin degradados) y el texto en blanco encima.
- **Fotos personales del equipo** como polaroid pegada al tablón: marco blanco, cinta amarilla, recta, y el logo de la empresa como pegatina redonda. Nada de fotos de personajes públicos descargadas de la web.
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
- **Posts de una sola imagen**: registro expresivo, con las reglas de `thc-estilos` para piezas de redes (formatos en `guia/05-formatos-y-layouts.md`), 1080 × 1350 o 1080 × 1080.
- **Webs, landings y emails**: usa la skill `thc-web`.

## Contenido

Las reglas de escritura son las de `guia/12-voz-y-escritura.md` de la marca: títulos que afirman, frases concretas, explicación en lugar de eslóganes, la lista de lo que no se escribe y nada inventado. Si aportas algo que no viene del material, dilo.