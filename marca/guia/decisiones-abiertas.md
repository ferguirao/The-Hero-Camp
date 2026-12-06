# Decisiones abiertas

Lo que esta guía decide sin que lo diga el Figma, o lo que el Figma deja sin resolver. Cada punto dice qué se ha hecho por ahora. Cuando se decida, se cambia aquí y en la sección correspondiente.

| # | Tema | Situación | Qué hace la guía hoy |
| --- | --- | --- | --- |
| 1 | **Grises** | Tres juegos distintos: Figma (`#1C2125`, `#5C7069`…), skill `thc-marca` (verdes derivados `#19494B`, `#486461`, `#C9D6D3`) y web (`#242424` en bordes). | Manda el Figma. **Skills de aplicación migradas (5 dic 2026):** `thc-marca` se retira y `thc-web`, `thc-carrusel-caso` y `thc-presentaciones` toman los valores de `marca/`. Falta migrar la web y el tema de Slidev de Course-Builder. |
| 2 | **Callout sobre claro** | El Figma lo pinta en lima (contraste 1,7:1, no se lee). Web y slides lo ponen en rosa. | Rosa sobre claro; lima solo sobre verde oscuro. |
| 3 | **Escala tipográfica en px** | El Figma da los niveles (H1–H6, Body L–XS…) pero el PDF no permite leer los tamaños exactos. | Calibrada a Body M = 16 px a partir de las proporciones del Figma. Confirmar con el archivo original. |
| 4 | **Espaciado, retícula, formatos y tamaños de logo** | No están en el Figma. | Propuesta (base 4 px, factores por formato, zona libre = ½ símbolo). |
| 5 | **Registro expresivo (bordes 2 px + sombras sólidas)** | Nace en la web, no en el Figma. | Se adopta para web, campañas y redes; las presentaciones y documentos usan el editorial. |
| 6 | **Tipografía técnica (mono)** | El Figma usa una monoespaciada en rótulos de la propia guía ("01. Concepto", hex de color) y el tema de slides usa DM Mono para kickers, pero no aparece como fuente de marca. | No es fuente de marca; los kickers van en H6 (DM Sans mayúsculas) o en Permanent Marker. |
| 7 | **Variante morada** | El Figma tiene exploraciones de portada sobre morado oscuro con acentos rosa. No está en la paleta. | No se usa. |
| 8 | **Reglas de doodles y "no usar"** | Marcadas TBD en el Figma. Faltan 4 de las 6 librerías de referencia. | Reglas tomadas de la skill `garabatos-thc` de Course-Builder (`08-ilustraciones.md`). |
| 9 | **Licencia de los garabatos** | ~~Pendiente~~ **Resuelto (5 dic 2026):** Fer confirma que tienen licencia y se pueden usar. | Se usan libremente en las piezas de THC. |
| 10 | **Ilustraciones de línea** | La persona saliendo de una caja (y otras) solo existen como imagen en el Figma. | Pendiente de exportarlas como SVG desde el Figma. |
| 11 | **Logo en SVG** | Solo hay SVG del apilado y del símbolo; horizontal y símbolo-arriba están en PNG negro/blanco. | Pendiente de exportarlos como SVG desde el Figma. |
| 12 | **Estilo de foto** | "Uso y estilo" marcado TBD en el Figma. | Completado con la web y las slides (`09-fotografia.md`). |
| 13 | **Símbolos por tipo de evento** | Aparece como requisito en las notas del Figma ("Símbolos para cada tipo de evento"), sin desarrollar. | Sin hacer. |
| 14 | **Colores de los ejemplos fuera de la paleta** | Algunos ejemplos del Figma usan un lila (~`#DEADEE`, bloques de contenido y fotografía) y un rosa muy claro (~`#FFD1E2`, portadas claras). Las slides de Course-Builder usan además un rosa claro `#FDE6EE` para "problema". Ninguno está en la paleta. | No se usan. Si se quieren, hay que añadirlos a la paleta con su rol. |
| 15 | **Componentes web** | El Figma no define botones, formularios ni navegación. | Se toman de la web en producción (`11-elementos-web.md`, `tokens/componentes-web.css`). Interruptor, avisos, migas, estados de error y deshabilitado son propuesta propia. El borde pasa de `#242424` (web) a verde oscuro. |
| 16 | **Fotos de ejemplo** | Las fotos de `fotografia/` salen de la web; su autor y licencia no están documentados, y varias parecen de banco. | Solo ilustran los patrones. Falta un banco de fotos propias (sesiones, profesores, alumnos) con permisos. |
| 17 | **Sub del titular** | El Figma lo pinta en gris medio. A Fer no le convence (5 dic 2026). | Mismo tamaño y color que el titular, en 400: el contraste lo da el peso. |
| 18 | **Textos girados** | El Figma y la web giran pegatinas, etiquetas y manuscritos. Fer pide evitarlo (5 dic 2026). | Ningún texto se gira. Solo los garabatos. |
