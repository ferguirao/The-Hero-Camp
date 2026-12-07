---
name: thc-estilos
description: Cómo aplicar la guía de estilos de The Hero Camp (color, tipografía, espaciado, layouts, logo, garabatos, fotos, iconos) a cualquier pieza, sea cual sea el formato o la herramienta. Úsala siempre que haya que crear, maquetar o revisar algo con la marca THC.
---

# Aplicar la marca de The Hero Camp

Esta skill no es de un formato: dice cómo usar la guía de estilos para cualquier cosa (slide, post, web, email, documento, miniatura, cartel). Los valores y las reglas están en la carpeta de la marca; aquí está el método.

## Dónde está la marca

- Si junto a este archivo hay una carpeta `marca/`, es esa (instalación desde `.zip`).
- Si no, es la raíz del plugin, dos niveles arriba (`../../`), que en el repo `ferguirao/The-Hero-Camp` es `marca/`.

Rutas, relativas a esa carpeta: `DESIGN.md` (resumen), `guia/` (detalle), `ejemplos/` (láminas de uso), `tokens/tokens.css` y `tokens/tokens.json`, `logos/`, `fuentes/`, `ilustraciones/` (con `indice.json`), `iconos/` y, solo en el repositorio, `referencia/THC-Referencia-Marca.pdf` (todas las láminas en un PDF para personas; no va en el .zip).

**Instalación desde `.zip`: iconos y garabatos en sprites.** claude.ai admite como mucho 200 archivos por skill, así que en el `.zip` los SVG sueltos de `iconos/light/`, `iconos/regular/` y los 93 garabatos de `ilustraciones/*.svg` van juntos en `iconos/light.svg`, `iconos/regular.svg` e `ilustraciones/principal.svg`: un `<symbol>` por archivo, con el mismo nombre sin `.svg`. Confeti, contorno, línea, logos, fotos y fuentes siguen sueltos, e `indice.json` no cambia (su `archivo` `x.svg` es el símbolo `x`). Para una web, pega el sprite oculto y usa `<svg><use href="#x"/></svg>`. Para tener el SVG suelto (Figma, documentos, incrustarlo en línea): `python3 extraer-svg.py marca/iconos/light.svg acuerdo acuerdo.svg` (el script está junto a este archivo; `--lista` da los nombres). Si existen las carpetas sueltas (repositorio o plugin), úsalas tal cual.

Esta carpeta es la fuente de verdad: si otro material (capturas, PDFs o diseños antiguos) dice otra cosa, manda esta carpeta.

**Lee siempre `DESIGN.md` entero antes de empezar, y mira las láminas de `ejemplos/`** (`combinaciones-por-fondo.png`, `jerarquia-tipografica.png`, `si-y-no.png`, `secuencia.png`; y `logo.png` e `ilustraciones-de-linea.png` cuando la pieza lleve logo o ilustración). `ejemplos/README.md` dice qué lámina mirar para cada tipo de pieza (portada, separador, persona, cita…): ábrela antes de componer esa pieza. Abre el archivo de `guia/` que toque cuando lo necesites; no los cargues todos de golpe.

## Método

Sigue los pasos en orden. Cada uno estrecha las opciones del siguiente.

1. **Formato.** Lienzo y factor de escala (`guia/05-formatos-y-layouts.md`): web ×1 (en móvil, la escala móvil de `guia/03-tipografia.md`, que solo baja los titulares), slide 1920×1080 ×2, redes 1080 ×2,25, A4 en pt. Multiplica la escala tipográfica y el espaciado por ese factor; no inventes tamaños.
2. **Registro.** Expresivo (web, landings, campañas, redes, email: bordes 2 px y sombras sólidas) o editorial (presentaciones, documentos, materiales de sesión: sin bordes ni sombras). Uno por pieza (`guia/06-elementos-graficos.md`).
3. **Layout.** Por lo que tiene que hacer la pieza: portada oscura o clara, apertura, separador, contenido, mensaje, cita, persona, cifras. Una intención por pieza o pantalla.
4. **Fondo.** Elígelo por su trabajo (tabla "Cuándo usar cada color" de `guia/02-color.md`): blanco para leer, gris sutil para agrupar, verde claro para la respuesta, verde oscuro para el peso, lima para cambiar de ritmo, rosa como excepción; en una secuencia, nunca dos oscuros seguidos. Respeta la proporción (blanco y verde oscuro dominan; lima ~8 %; rosa y amarillo, detalles).
5. **Texto.** Aplica la tabla de color por fondo de `guia/02-color.md` y elige cada estilo con "Cuándo usar cada estilo" de `guia/03-tipografia.md`. DM Sans para todo; Permanent Marker solo en un acento corto y en mayúsculas (≤ 30 caracteres, ≤ 20 % de la superficie, uno por bloque). Una expresión destacada por titular (700 o subrayado lima). Interletrado e interlineado: los de la tabla de `guia/03-tipografia.md` para el nivel y el registro de la pieza (en código, los tokens `--tracking-*` e `--interlinea-*`, y `.registro-expresivo` en web y redes); nunca a ojo, nunca tracking negativo en texto de lectura ni en Permanent Marker.
6. **Logo.** Archivo de `logos/` (SVG si puedes, `currentcolor` en HTML), versión según el hueco (apilado, símbolo arriba, horizontal, símbolo), color según el fondo (o bicolor con el símbolo en lima), zona libre de medio símbolo, misma esquina en toda la serie. En separadores, solo el símbolo como marca de agua al 14 % (`guia/07-logo.md`, lámina `ejemplos/logo.png`).
7. **Garabato o ilustración de línea.** ¿La pieza lo pide (portada, separador, cierre, llamada a la acción)? En portadas, separadores y cierres sin foto, mira primero las ilustraciones de línea (`ilustraciones/linea/`, lámina `ejemplos/ilustraciones-de-linea.png`): una, grande, en la mitad opuesta al título. Si no, elige un garabato en `ilustraciones/indice.json` por `significado` y `roles` (colecciones `principal`, `contorno`, `confeti`), en el color que toca sobre ese fondo, en una esquina y sin tapar texto. Si ninguno encaja, ninguno (`guia/08-ilustraciones.md`).
8. **Foto, iconos y elementos web.** Foto real del estilo adecuado (documental, retrato, bodegón); si la pieza presenta a un entrenador de THC, su nombre, cargo y retrato salen de la skill `thc-entrenadores`, nunca de una foto de banco; si no hay foto propia y la pieza gana con una, de ambiente o concepto, elígela del banco de la marca (`buscar-foto.py banco` para listar y `usar NOMBRE --a RUTA` para copiarla con su crédito; funciona sin red ni clave; `fotografia/banco/indice.json` dice escena, usos y avisos de cada una) y solo si ninguna encaja, y hay red y clave, búscala fuera con `buscar-foto.py buscar` (Pexels o Pixabay; está junto a este archivo; claves, condiciones y límites en "Fotos de banco con Pexels y Pixabay" de `guia/09-fotografia.md`: nunca como retrato o foto de equipo, alumnos o clientes, siempre con crédito en la pieza) colocada con uno de los diez patrones de "La imagen en la composición" y con la proporción de "Layouts por formato" (`guia/09-fotografia.md`, láminas `ejemplos/fotografia-layouts.png`, `imagenes-en-composicion.png` y `fotografia-tratamiento.png`): B/N si lleva algo encima, velo verde oscuro al 78 % si lleva texto. En webs, landings y emails, botones, formularios y navegación salen de `guia/11-elementos-web.md` y `tokens/componentes-web.css` (un primario lima por vista). Iconos solo Phosphor light (regular por debajo de 24 px), del subconjunto `iconos/` si está, sueltos, en el color del texto y solo para función; si hace falta emoción, garabato (`guia/10-iconografia.md`, lámina `ejemplos/iconografia.png`).
9. **Comprueba** con la lista de `DESIGN.md` y, si puedes, mira el resultado renderizado (captura o PDF) antes de entregarlo. Compáralo con la lámina que le toca (`ejemplos/README.md`) y con `ejemplos/si-y-no.png`.

## Según la herramienta

| Herramienta | Cómo meter la marca |
| --- | --- |
| HTML, CSS, React, Astro, Slidev, emails | Copia `tokens/tokens.css` (usa los roles: `--fondo`, `--titular`, `--texto`, `--accion`…). SVG del logo y de los garabatos incrustados, recoloreados con `color`. Fuentes desde Google Fonts o `fuentes/web/` |
| Imágenes (posts, carruseles, miniaturas) | Maqueta en HTML con los tokens y exporta a PNG al tamaño exacto del formato (por ejemplo con Playwright) |
| Word, PowerPoint, Keynote, Google Docs/Slides | Hex de `tokens/tokens.json`; instala o incrusta `fuentes/escritorio/*.ttf`; logos PNG o SVG de `logos/` |
| Figma, Canva | Hex de la paleta, fuentes de `fuentes/escritorio/`, logos SVG de `logos/svg/`, garabatos e ilustraciones de línea SVG de `ilustraciones/` |

## Si hay una skill de aplicación

Las skills de un formato concreto (`thc-web`, `thc-presentaciones`) deciden estructura y componentes de su formato. Los colores, las fuentes, el logo y los garabatos salen siempre de esta guía; si una skill de aplicación da otro valor, manda esta guía (ver `guia/decisiones.md`, punto 1).

## El texto también es marca

Si escribes o retocas el texto de la pieza (titulares, botones, un post, el cuerpo de un email), lee antes `guia/12-voz-y-escritura.md`: voz, reglas, lo que no se escribe y cómo es cada tipo de texto. Si el texto te lo dan literal, se respeta tal cual.

## No inventes

- Ningún color fuera de la paleta, ningún gris "parecido", ninguna fuente nueva.
- Ningún dato, cifra, nombre ni testimonio que no te hayan dado: deja un hueco marcado.
- Si la guía no resuelve algo, mira `guia/decisiones.md`: todo lo que está ahí está decidido y se aplica sin preguntar. Si no está, decide lo más sobrio y dilo al entregar.
