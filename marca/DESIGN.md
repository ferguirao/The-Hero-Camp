# The Hero Camp · DESIGN.md

Esta es la guía de la marca de The Hero Camp y el punto de partida para crear cualquier pieza con ella: web, slide, post, documento, email o vídeo. Lee esta página entera y baja a `guia/` cuando necesites el detalle.

**Antes de crear nada, mira las láminas de [`ejemplos/`](ejemplos/README.md)**: combinaciones por fondo, jerarquía tipográfica, fotografía, iconos, ilustraciones, logo, elementos web, sí y no, y una secuencia completa. Los valores exactos están en `tokens/` y los archivos en `logos/`, `ilustraciones/`, `iconos/`, `fuentes/` y `fotografia/`. Todo junto, en un PDF: [`referencia/THC-Referencia-Marca.pdf`](referencia/THC-Referencia-Marca.pdf).

**La fuente de verdad es este repositorio.** Si una captura, un PDF o un diseño anterior dice otra cosa, manda lo que está aquí. Las decisiones están cerradas en `guia/decisiones.md`.

## Esencia

**Mismo ADN, nueva energía.** Dominio técnico del producto + cercanía de quien se mancha las manos. Toda pieza tiene los dos polos: **estructura profesional** (DM Sans, retícula, blanco, verde oscuro) y **trazo humano** encima (manuscrito, garabatos, fotos reales). Manda la estructura. → [guia/01-concepto.md](guia/01-concepto.md)

## Color

| | Hex | Para |
| --- | --- | --- |
| Verde lima | `#98DA01` | Acción, realce, subrayado, separadores. Nunca como texto sobre claro |
| Verde oscuro | `#003133` | Fondos de peso, titulares, logo |
| Verde claro | `#EAFFBF` | Fondos de realce |
| Rosa | `#E83B83` | Manuscrito sobre claro, detalles, foco |
| Amarillo | `#FFDA23` | Pegatinas, manuscrito sobre oscuro, detalles |
| Negro | `#1C2125` | Texto |
| Gris oscuro | `#5C7069` | Texto de apoyo |
| Gris medio / claro / sutil | `#9DAFA9` / `#C7D1CE` / `#F4F6F5` | Apoyo sobre oscuro / líneas / fondos de caja |
| Blanco | `#FFFFFF` | Fondo principal |

Proporción: blanco ≈ verde oscuro (30 % cada uno) > verde claro (23 %) > lima (8 %) > neutros > rosa y amarillo (2 %). **Cada fondo tiene un trabajo**: blanco para leer, gris sutil para agrupar, verde claro para la respuesta, verde oscuro para el peso, lima para cambiar de ritmo, rosa como excepción. **El fondo decide el color del texto**: sobre verde oscuro todo es blanco, gris medio, lima o amarillo; sobre claro, verde oscuro, negro y gris oscuro. → [guia/02-color.md](guia/02-color.md)

## Tipografía

- **DM Sans** para todo. Pesos 400, 600 y 700.
- **Permanent Marker** solo para acentos y siempre en MAYÚSCULAS: ≤ 30 caracteres, ≤ 20 % de la superficie, una vez por bloque, siempre recto (ningún texto se gira).
- Escala, web en escritorio (×2 en slides 1920, ×2,25 en redes 1080): Display 80/600 (portadas) · H1 66/600 · H2 40/400 · H3 32/600 · H4 24/600 · H5 20/600 · H6 16/600 mayúsculas · Body 18/16/14/12 · Botón 16/14 en 700 · Overline 18. En móvil (≤ 760 px) solo bajan los titulares: Display 44 · H1 40 · H2 32 · H3 26 · H4 22 · H5 18 · H6 14.
- Titulares en minúscula normal, una expresión destacada.
- Interletrado e interlineado por nivel (en em y sin unidad, valen en cualquier formato). Editorial (slides, documentos) / expresivo (web, redes): H1 −0.02em·1.1 / −0.04em·1.05 · H2 −0.02em·1.15 / −0.04em·1.1 · H3 −0.01em·1.2 / −0.03em·1.15 · display de portada −0.03em·1.05 / −0.045em·1.02. En los dos: cuerpo a 0 con 1.5 (1.35 si va a 30–40 px en slides o redes), etiquetas en mayúsculas +0.06em (+0.08em a 12 px), Permanent Marker a 0 (nunca negativo) con 1.1, cifras grandes con interlineado 1.
→ [guia/03-tipografia.md](guia/03-tipografia.md)

## Espacio y formatos

Escala de 4 px (4, 8, 12, 16, 24, 32, 48, 64, 96, 128). Mucho blanco. Layouts: portada oscura, portada clara, apertura, separador, contenido, mensaje, cita, persona, cifras. → [guia/04-espaciado-y-reticula.md](guia/04-espaciado-y-reticula.md) · [guia/05-formatos-y-layouts.md](guia/05-formatos-y-layouts.md)

## Elementos gráficos

Dos registros que no se mezclan: **expresivo** (web, redes: bordes 2 px verde oscuro, sombras sólidas, esquinas rectas) y **editorial** (slides, documentos: sin bordes ni sombras). Subrayado de rotulador lima, trazo corto, pegatina, sticky, marco dibujado. Nunca sombras difuminadas, degradados ni efectos. → [guia/06-elementos-graficos.md](guia/06-elementos-graficos.md)

## Logo, ilustraciones, fotos, iconos

- **Logo** en `logos/` (apilado, horizontal, símbolo arriba, símbolo; todos en SVG, también bicolor con el símbolo en lima). Verde oscuro o bicolor sobre claro; bicolor, lima o blanco sobre verde oscuro; blanco sobre rosa y foto; solo el símbolo al 14 % en separadores. Zona libre ½ símbolo. Nunca como texto. → [guia/07-logo.md](guia/07-logo.md), lámina `ejemplos/logo.png`
- **Garabatos** en `ilustraciones/` (93 + 12 de confeti + 9 de contorno, un color, `indice.json` para elegir por significado). Uno por pieza, en una esquina, que acompañe. → [guia/08-ilustraciones.md](guia/08-ilustraciones.md)
- **Ilustraciones de línea** en `ilustraciones/linea/` (persona saliendo de la caja, sol, ovillo, collar de bucles, rizo con flecha): grandes y protagonistas, solo en portadas, separadores y cierres, una por pieza, sueltas y nunca enmarcadas ni en el hueco de una foto. → [guia/08-ilustraciones.md](guia/08-ilustraciones.md), lámina `ejemplos/ilustraciones-de-linea.png`
- **Fotos**: documental, retratos con actitud, bodegones. Reales antes que stock; si no hay propia, una del banco de la marca (skill `thc-fotos`, sin crédito; nunca con nombre de una persona de THC); entrenadores, con `thc-entrenadores`. Color natural si va limpia; B/N si lleva algo encima; el único velo es verde oscuro al 78 %. Diez patrones de composición (a sangre con velo, al lado del texto, retrato B/N con marco, bodegón intervenido, en tarjeta, retrato en círculo, pausa a sangre, silueta recortada con garabatos, mosaico, foto enmarcada) con proporciones fijas por formato; una foto protagonista por pieza y el texto nunca encima sin velo. → [guia/09-fotografia.md](guia/09-fotografia.md), láminas `ejemplos/fotografia-tratamiento.png`, `ejemplos/imagenes-en-composicion.png` y `ejemplos/fotografia-layouts.png`
- **Iconos**: Phosphor, peso light (regular por debajo de 24 px), en el color del texto que acompañan. Subconjunto de 80 en `iconos/`. Función, no emoción: si hace falta emoción, es un garabato. → [guia/10-iconografia.md](guia/10-iconografia.md), lámina `ejemplos/iconografia.png`

## Elementos web

Botones (primario lima, uno por vista; oscuro; secundario; enlace), formularios (etiqueta encima, borde 2 px, foco con sombra rosa, error en rosa), cabecera, pestañas, tarjetas, acordeón, chips, pegatina y avisos, todos del registro expresivo. CSS de referencia en `tokens/componentes-web.css`. → [guia/11-elementos-web.md](guia/11-elementos-web.md), lámina `ejemplos/elementos-web.png`

## Voz y escritura

La voz tiene los mismos dos polos que el diseño: sabe de producto y habla como gente como tú, y manda lo primero. Frases concretas (un nombre, un ejemplo, un número), titulares que afirman, explicación en lugar de eslóganes y nada inventado. Hay una lista de palabras y estructuras que no se escriben. → [guia/12-voz-y-escritura.md](guia/12-voz-y-escritura.md)

## Comprobación antes de entregar

- [ ] Solo colores de la paleta; ningún gris ni lima "a ojo".
- [ ] El texto respeta la tabla de color por fondo (nada oscuro sobre verde oscuro, nada de lima como texto sobre claro, rosa solo a partir de 24 px).
- [ ] DM Sans en todo salvo los acentos en Permanent Marker, cortos y uno por bloque.
- [ ] Interletrado e interlineado de la tabla de `guia/03-tipografia.md` para cada nivel y el registro de la pieza.
- [ ] Una idea por pieza o pantalla, mucho blanco, todo alineado a la retícula.
- [ ] Logo desde `logos/`, con su zona libre y en el color que toca.
- [ ] Como mucho un garabato o una ilustración de línea por pieza, elegido por significado y sin tapar texto.
- [ ] Fotos reales y con permiso; iconos solo Phosphor light, sueltos y en el color del texto.
- [ ] Un solo registro (expresivo o editorial).
- [ ] El texto pasa la comprobación de `guia/12-voz-y-escritura.md`: titulares que afirman, nada genérico, nada inventado.
- [ ] Comparada con la lámina que le toca (`ejemplos/README.md`).

## Qué hay en esta carpeta

```
marca/
  DESIGN.md                 este archivo
  guia/                     la guía completa, por temas, y decisiones.md
  tokens/tokens.css|json    los valores para código y herramientas
  tokens/componentes-web.css botones, formularios, navegación y contenido para web
  logos/svg|png             todas las versiones del logo
  fuentes/web|escritorio    DM Sans y Permanent Marker (woff2 y ttf) con sus licencias
  ilustraciones/            garabatos, confeti, contorno (contorno/) e ilustraciones de línea (linea/), con indice.json
  iconos/light|regular      subconjunto de iconos Phosphor con indice.json y licencia MIT
  fotografia/               fotos de ejemplo para los patrones de imagen
  ejemplos/                 láminas hechas con los tokens (qué va con qué) y su fuente
  referencia/               PDF de referencia con todas las láminas y su generador
  skills/thc-estilos/       skill para que Claude aplique esta guía a cualquier pieza
  .claude-plugin/           esta carpeta es también el plugin "marca"
```

## Procedencia de los archivos

| Carpeta | Viene de |
| --- | --- |
| `logos/svg/logo-apilado-*` | Skill `thc-marca` (retirada; estaba en `plugins/comunicacion`), mismos vectores que la web |
| `logos/svg/logo-horizontal-*`, `logo-simbolo-arriba-*`, `*-bicolor-*` | Reconstruidos con las letras del apilado sobre los PNG de Course-Builder (ver `guia/07-logo.md`) |
| `logos/svg/simbolo-*` | Web, `src/components/BrandMark.astro` |
| `logos/png/` | Course-Builder, `compartido/marca/logo/` |
| `ilustraciones/` | Course-Builder, `compartido/marca/ilustraciones/` |
| `ilustraciones/linea/`, `ilustraciones/contorno/` | Vectores del diseño de marca; la persona es un trazado provisional de un JPEG (ver `guia/08-ilustraciones.md`) |
| `iconos/` | Phosphor Icons 2.1 (`@phosphor-icons/core`, MIT), renombrados en español |
| `fuentes/web/` | Web, `public/assets/*.woff2` |
| `fuentes/escritorio/` y licencias | Repositorio de Google Fonts |
| `referencia/` | Generado con `referencia/fuente/generar.py` a partir de los tokens, los logos, las ilustraciones y las láminas de `ejemplos/` |
| `fotografia/` | Web, `public/assets/` (fotos y retratos del equipo) |
| `tokens/componentes-web.css` | Web, `public/styles.css`, `interactions.css`, `refinements.css`, `forms-access.css`, pasados a los tokens |
