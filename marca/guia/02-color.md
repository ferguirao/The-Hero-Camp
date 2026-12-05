# 2. Color

> Fuente: Figma, sección "03. Color" (`referencias/03-*`). Tokens en `tokens/tokens.css` y `tokens/tokens.json`.

Partimos del verde lima de siempre, pero más cómodo, más legible y más flexible; lo acompañan colores más cálidos y contemporáneos que aportan solidez. Los acentos dan el contraste y el dinamismo.

## Paleta

### Marca

| Color | Hex | RGB | Rol | Uso |
| --- | --- | --- | --- | --- |
| Verde lima | `#98DA01` | 155 218 1 | Primario | Acción, realce, ilustraciones, fondos de separador |
| Verde oscuro | `#003133` | 0 49 51 | Marca oscuro | Fondos, titulares, ilustraciones |
| Verde claro | `#EAFFBF` | 234 255 191 | Superficie de marca | Fondos de realce |
| Rosa | `#E83B83` | 232 59 131 | Acento | Detalles, manuscrito sobre claro, foco |
| Amarillo | `#FFDA23` | 255 218 35 | Acento | Detalles, pegatinas, manuscrito sobre oscuro |

### Neutros

| Color | Hex | Uso |
| --- | --- | --- |
| Negro | `#1C2125` | Texto principal |
| Gris oscuro | `#5C7069` | Texto de apoyo |
| Gris medio | `#9DAFA9` | Texto de apoyo grande (subtítulos), apoyo sobre verde oscuro |
| Gris claro | `#C7D1CE` | Líneas y divisores |
| Gris sutil | `#F4F6F5` | Fondo secundario: áreas o cajas |
| Blanco | `#FFFFFF` | Fondo principal |

No uses otros grises ni negros (`#000`, `#242424`, `#666`…), ni variantes del lima "a ojo".

## Proporción

De más a menos presencia en el conjunto de una pieza o campaña (`referencias/03-color-proporcion.jpg`):

| Blanco | Verde oscuro | Verde claro | Lima | Neutros | Rosa | Amarillo |
| --- | --- | --- | --- | --- | --- | --- |
| ~30 % | ~30 % | ~23 % | ~8 % | ~4 % | ~2 % | ~2 % |

- El lima es la sal: si una pieza parece "verde lima", sobra lima.
- Rosa y amarillo son detalles. Nunca un fondo grande, salvo un separador o una creatividad puntual.

## Qué texto va sobre cada fondo

Elige primero el fondo; el fondo decide el resto.

| Fondo | Titular | Texto | Apoyo | Manuscrito | Palabra destacada |
| --- | --- | --- | --- | --- | --- |
| Blanco / gris sutil | verde oscuro | negro | gris oscuro | rosa | subrayado lima detrás |
| Verde claro | verde oscuro | negro | gris oscuro | verde oscuro o rosa | subrayado lima detrás |
| Verde oscuro | blanco | blanco | gris medio | lima o amarillo | el texto en lima |
| Lima | verde oscuro | verde oscuro | verde oscuro | verde oscuro | — |
| Rosa | blanco, solo titulares grandes | — | — | blanco | — |
| Amarillo (franjas, pegatinas) | verde oscuro | verde oscuro | — | verde oscuro | — |
| Foto | blanco sobre overlay verde oscuro | blanco | — | lima | — |

## Contraste (WCAG)

Medido con los hex de la paleta. AA pide 4,5:1 en texto normal y 3:1 en texto grande (≥24 px, o ≥19 px en negrita).

| Combinación | Ratio | Vale para |
| --- | --- | --- |
| Verde oscuro / negro sobre blanco | 14,1 / 16,2 | Todo |
| Gris oscuro sobre blanco | 5,3 | Todo |
| Gris medio sobre blanco | 2,3 | Nada que haya que leer; solo subtítulos muy grandes de apoyo |
| Rosa sobre blanco | 3,9 | Solo texto grande (el manuscrito siempre ≥ 20 px) |
| Lima sobre blanco | 1,7 | **Nunca como texto**: solo subrayado, figuras e ilustraciones |
| Blanco sobre verde oscuro | 14,1 | Todo |
| Lima / amarillo sobre verde oscuro | 8,3 / 10,3 | Todo |
| Gris medio sobre verde oscuro | 6,2 | Todo |
| Verde oscuro sobre lima | 8,3 | Todo |
| Blanco sobre rosa | 3,9 | Solo texto grande |

> El Figma muestra el "Callout" en lima sobre fondo claro. Con 1,7:1 no se lee, así que sobre claro el manuscrito va en **rosa** (como en la web y en las slides). Ver `decisiones-abiertas.md`.

## Degradados y efectos

- Sin degradados de color entre colores de marca, sin efectos de cristal ni brillos.
- Se permite un **overlay de verde oscuro** sobre fotos de fondo (opacidad 70–85 %) para poner texto encima.
- Las sombras, si las hay, son sólidas y del color de marca (ver `06-elementos-graficos.md`).
