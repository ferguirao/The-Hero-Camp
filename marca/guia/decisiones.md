# Decisiones de la guía

Lo que esta guía decide sin que lo diga el Figma, o donde el Figma se queda corto. Todo lo de la primera tabla está **cerrado** (aprobado por Fer, 6 dic 2026): se aplica tal cual y no hay que preguntar. Si algún día cambia, se cambia aquí y en la sección correspondiente.

## Decididas

| # | Tema | Por qué hacía falta decidir | Decisión |
| --- | --- | --- | --- |
| 1 | **Grises** | Había tres juegos: Figma (`#1C2125`, `#5C7069`…), la antigua skill `thc-marca` (verdes derivados `#19494B`, `#486461`, `#C9D6D3`) y la web (`#242424` en bordes). | **Mandan los neutros del Figma** (`02-color.md`). `thc-marca` está retirada y las skills de aplicación toman los valores de `marca/`. La web y el tema de Slidev de Course-Builder se alinean con estos valores cuando se toquen; si dan otro valor, manda esta guía. |
| 2 | **Manuscrito sobre fondo claro** | El Figma pinta el callout en lima sobre claro (contraste 1,7:1, no se lee). Web y slides lo ponen en rosa. | **Rosa sobre claro**; lima o amarillo solo sobre verde oscuro; verde oscuro sobre lima o verde claro. |
| 3 | **Escala tipográfica en px** | El Figma da los niveles (H1–H6, Body L–XS…) pero el PDF no deja leer los tamaños exactos. | **La escala de `03-tipografia.md`**, calibrada a Body M = 16 px a partir de las proporciones del Figma. |
| 4 | **Espaciado, retícula, formatos y tamaños de logo** | El Figma no los fija. | **Escala de 4 px** (`04-espaciado-y-reticula.md`), **factores por formato** (`05-formatos-y-layouts.md`) y **zona libre del logo = ½ símbolo** con sus tamaños mínimos (`07-logo.md`). |
| 5 | **Dos registros** | Los bordes de 2 px y las sombras sólidas nacen en la web, no en el Figma. | **Expresivo** (bordes 2 px + sombras sólidas) para web, campañas, redes y emails; **editorial** (sin bordes ni sombras) para presentaciones, documentos y materiales de formación. Nunca se mezclan en una pieza (`06-elementos-graficos.md`). |
| 6 | **Tipografía técnica (mono)** | El Figma usa una monoespaciada en rótulos de la propia guía y el tema de slides usa DM Mono en kickers. | **No es fuente de marca.** Los kickers van en H6 (DM Sans mayúsculas) o en Permanent Marker. |
| 7 | **Variante morada** | El Figma explora portadas sobre morado oscuro con acentos rosa. | **Fuera.** No se usa. |
| 8 | **Reglas de garabatos y "no usar"** | Marcadas TBD en el Figma; faltan 4 de las 6 librerías de referencia. | **Las de `08-ilustraciones.md`** (tomadas de la skill `garabatos-thc` de Course-Builder). Se trabaja con las librerías que hay. |
| 9 | **Licencia de los garabatos** | No estaba documentada. | **Se pueden usar** en cualquier pieza de THC (confirmado por Fer, 5 dic 2026). |
| 10 | **Estilo de foto** | "Uso y estilo" y "No usar" marcados TBD en el Figma. | **El de `09-fotografia.md`**, completado con la web y las slides: encuadre, luz, color, sujetos y autenticidad por estilo, y la lista de lo que no se hace. |
| 11 | **Símbolos por tipo de evento** | Aparece en las notas del Figma ("Símbolos para cada tipo de evento"), sin desarrollar. | **No hay símbolos propios por evento.** Cada tipo de evento se distingue por su kicker (H6) y su foto; si hace falta un icono, Material Symbols (`10-iconografia.md`). |
| 12 | **Lila, rosa claro y otros colores de los ejemplos** | Algunos ejemplos del Figma usan un lila (~`#DEADEE`) y un rosa muy claro (~`#FFD1E2`); las slides de Course-Builder, un rosa claro `#FDE6EE` para "problema". | **Fuera de la paleta.** En su lugar, verde claro o gris sutil. De esos ejemplos se toma la composición, no el color. |
| 13 | **Componentes web** | El Figma no define botones, formularios ni navegación. | **Los de `11-elementos-web.md` y `tokens/componentes-web.css`**, tomados de la web en producción, con interruptor, avisos, migas y estados de error y deshabilitado añadidos. El borde pasa de `#242424` (web) a verde oscuro. |
| 14 | **Fotos de ejemplo** | Las fotos de `fotografia/` salen de la web; su autor y licencia no están documentados. | **Solo ilustran los patrones**; no se usan en piezas nuevas. Para piezas: fotos propias o de bancos con licencia clara (`09-fotografia.md`). |
| 15 | **Sub del titular** | El Figma lo pinta en gris medio; a Fer no le convence (5 dic 2026). | **Mismo tamaño y color que el titular, en 400**: el contraste lo da el peso. |
| 16 | **Textos girados** | El Figma y la web giran pegatinas, etiquetas y manuscritos; Fer pide evitarlo (5 dic 2026). | **Ningún texto se gira.** Solo los garabatos. |
| 17 | **Tratamientos de foto con valores** | El Figma solo dice "color, B/N, overlay verde oscuro" sin valores. | **Seis tratamientos** (`09-fotografia.md`): color natural (+5–10 de temperatura, saturación ≤ +10), B/N (desaturado 100 %, contraste +10 %), B/N con velo `#003133` al **78 %** (70–85 %, modo normal), B/N con caja de color, silueta recortada y círculo. B/N siempre que la foto lleve algo encima. |
| 18 | **Recortes y máscaras** | El Figma no los define; la web usa círculos y la propuesta pedía recortes con garabatos. | **Solo rectángulo, círculo (retratos de rejilla) y silueta de persona** (patrón 8, con garabatos por detrás). Nada de blobs, hexágonos ni máscaras con forma. |
| 19 | **Cuatro patrones nuevos** | Los seis patrones de la guía no cubrían pausas, recortes, mosaicos ni láminas interiores de redes. | **Pausa a sangre (7), silueta recortada con garabatos (8), mosaico 1 + 2 (9) y foto enmarcada (10).** Lámina `ejemplos/fotografia-layouts.png`. |
| 20 | **Proporciones y medidas por formato** | El Figma no fija proporciones de foto. | **Las de "Layouts por formato" y "Medidas por formato"** en `09-fotografia.md` (slides 16:9 / 8:9 / ~3:5, web 4:5 / 21:9 / 16:10 / 1:1, email 2:1, redes 4:5 / 1:1 / 9:16, OG 1,91:1), con tamaño de origen mínimo y exportación. |
| 21 | **Rejillas de fotos** | Sin regla en el Figma. | **Máximo tres fotos** fuera de rejillas de personas o tarjetas; una manda (≥ 55 % del ancho); medianil de la retícula; mismo tratamiento y proporción. |
| 22 | **Encuadre** | Sin regla en el Figma. | **Tercios, mirada hacia el texto, recorte por articulaciones y un punto focal común** al adaptar una foto a varios formatos. No se espeja una foto con texto, logos o personas reconocibles. |

## Pendiente de Figma (Fer o Jacobo)

Lo único que falta no es una decisión, sino archivos que solo se pueden sacar del Figma original.

| Qué | Situación | Mientras tanto |
| --- | --- | --- |
| **Ilustraciones de línea en SVG** | La persona saliendo de una caja (`referencias/07-ejemplo-portada-ilustracion.jpg`) y las demás solo existen como imagen. | No se usan; en su lugar, un garabato de `ilustraciones/`. |
| **Logo horizontal y logo con símbolo arriba en SVG** | Solo hay SVG del apilado y del símbolo; estas dos versiones están en PNG negro y blanco. | PNG, o como máscara (CSS `mask-image`) para otro color (`07-logo.md`). |
