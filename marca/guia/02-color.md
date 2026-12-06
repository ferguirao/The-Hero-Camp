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
| Gris medio | `#9DAFA9` | Texto de apoyo sobre verde oscuro (kicker, nota) |
| Gris claro | `#C7D1CE` | Líneas y divisores |
| Gris sutil | `#F4F6F5` | Fondo secundario: áreas o cajas |
| Blanco | `#FFFFFF` | Fondo principal |

No uses otros grises ni negros (`#000`, `#242424`, `#666`…), ni variantes del lima "a ojo" (los ejemplos del Figma tienen algunas: `#9FE501`, `#A0E600`, `#71A300`, y el lima antiguo `#ABF600`), ni un rosa oscurecido para texto: si el rosa no llega al contraste, el texto va en verde oscuro.

**Única excepción fuera de la paleta:** el amarillo pálido `#FFF3B0` del sticky (`06-elementos-graficos.md`), solo para ese elemento y en el registro editorial. Con texto verde oscuro da 12,6:1.

## Proporción

De más a menos presencia en el conjunto de una pieza o campaña (`referencias/03-color-proporcion.jpg`):

| Blanco | Verde oscuro | Verde claro | Lima | Neutros | Rosa | Amarillo |
| --- | --- | --- | --- | --- | --- | --- |
| ~30 % | ~30 % | ~23 % | ~8 % | ~4 % | ~2 % | ~2 % |

- El lima es la sal: si una pieza parece "verde lima", sobra lima.
- Rosa y amarillo son detalles. Nunca un fondo grande, salvo un separador o una creatividad puntual.

## Cuándo usar cada color

Decide por **lo que tiene que hacer** cada pieza o bloque, no por variar. Lámina: [`ejemplos/combinaciones-por-fondo.png`](../ejemplos/combinaciones-por-fondo.png).

| Si la pieza o el bloque tiene que… | Fondo | Por qué |
| --- | --- | --- |
| Explicar, leerse, trabajar (contenido, artículos, fichas, la mayoría de slides) | **Blanco** | Es el fondo por defecto; da el aire y la profesionalidad |
| Agrupar algo dentro de una pieza blanca (caja, tabla, lista de datos, "antes") | **Gris sutil** | Separa sin llamar la atención |
| Señalar la respuesta, lo recomendado, lo que se lleva el alumno ("ahora", la solución, el contacto) | **Verde claro** | Realce de marca sin peso |
| Abrir o cerrar, dar peso, decir el mensaje clave, presentar una oferta o a una persona | **Verde oscuro** | Es la voz seria de la marca |
| Cambiar de ritmo: separar partes, enseñar cifras | **Lima** | Energía; si aparece en todas partes deja de funcionar |
| Romper la serie una vez (un separador especial, una creatividad de campaña) | **Rosa** | Excepción, con texto grande y poco |
| Avisar de algo corto y urgente (novedad, plazas, fecha) | **Amarillo** en una pegatina o franja, nunca como fondo de una pieza | Llama la atención en pequeño |
| Poner texto sobre una foto | **Foto con overlay verde oscuro** | Se lee y sigue siendo THC |

### Reglas de combinación

- **Una pieza, un fondo dominante.** Dentro, como mucho un bloque de otro fondo (gris sutil o verde claro sobre blanco; blanco sobre verde oscuro en tarjetas).
- **En una secuencia** (deck, carrusel, web): el blanco manda; el verde oscuro abre, cierra y marca los momentos clave; el lima solo en separadores o cifras; nunca dos oscuros seguidos. Lámina: [`ejemplos/secuencia.png`](../ejemplos/secuencia.png).
- **Un acento por pieza.** Si ya hay rosa (manuscrito), el garabato va en verde oscuro o lima, no también en rosa. El amarillo no convive con el rosa en el mismo bloque.
- **Acción siempre lima** (botón, enlace, flecha de "siguiente"). Sobre lima, la acción va en verde oscuro.
- **Significado fijo en una serie:** si el rosa marca "lo que no funciona", lo marca en toda la serie.

## Qué texto va sobre cada fondo

Elige primero el fondo; el fondo decide el resto. Lámina con los seis fondos aplicados: [`ejemplos/combinaciones-por-fondo.png`](../ejemplos/combinaciones-por-fondo.png). Errores típicos: [`ejemplos/si-y-no.png`](../ejemplos/si-y-no.png). Los ratios de cada combinación están en "Contraste (WCAG)", más abajo.

| Fondo | Titular | Texto | Apoyo | Manuscrito | Palabra destacada |
| --- | --- | --- | --- | --- | --- |
| Blanco / gris sutil | verde oscuro | negro | gris oscuro | rosa (≥ 24 px) | subrayado lima detrás |
| Verde claro | verde oscuro | negro | gris oscuro | verde oscuro, o rosa ≥ 24 px | subrayado lima detrás |
| Verde oscuro | blanco | blanco | gris medio | lima o amarillo | el texto en lima |
| Lima | verde oscuro | verde oscuro | verde oscuro | verde oscuro | — |
| Rosa | blanco, solo titulares ≥ 24 px | — | — | blanco (≥ 24 px) | — |
| Amarillo (franjas, pegatinas) | verde oscuro | verde oscuro | — | verde oscuro | — |
| Foto | blanco sobre overlay verde oscuro | blanco | — | lima (≥ 24 px, o overlay ≥ 85 %) | — |

## Contraste (WCAG)

Calculado con la fórmula de WCAG 2.2 sobre los hex de la paleta (revisado el 6 dic 2026). AA pide **4,5:1** en texto normal y **3:1** en texto grande y en elementos de interfaz (bordes de campos, indicador de foco). Texto grande = **≥ 24 px**, o ≥ 18,7 px en negrita (700). Permanent Marker solo tiene peso 400, así que el manuscrito cuenta como grande **a partir de 24 px**.

### Combinaciones permitidas

| Texto o elemento | Fondo | Ratio | Vale para |
| --- | --- | --- | --- |
| Verde oscuro | Blanco / gris sutil / verde claro | 14,1 / 13,0 / 13,2 | Todo |
| Negro | Blanco / gris sutil / verde claro | 16,2 / 15,0 / 15,1 | Todo |
| Gris oscuro | Blanco / gris sutil / verde claro | 5,3 / 4,9 / 4,9 | Todo |
| Rosa | Blanco / gris sutil / verde claro | 3,9 / 3,6 / 3,6 | **Solo texto ≥ 24 px** (manuscrito, titulares) e indicador de foco. Nunca texto de lectura |
| Blanco | Verde oscuro | 14,1 | Todo |
| Lima / amarillo | Verde oscuro | 8,3 / 10,3 | Todo |
| Gris medio | Verde oscuro | 6,2 | Todo |
| Verde oscuro | Lima | 8,3 | Todo |
| Verde oscuro | Amarillo | 10,3 | Todo |
| Blanco | Rosa | 3,9 | Solo texto ≥ 24 px |
| Blanco | Foto con overlay verde oscuro al 70 % (peor caso: foto blanca) | 5,5 | Todo |
| Lima / amarillo | Foto con overlay al 70 % (peor caso) | 3,2 / 4,0 | Solo ≥ 24 px; con overlay ≥ 85 %, todo (5,3 / 6,5) |
| Rosa (foco) | Verde oscuro | 3,6 | Indicador de foco sobre oscuro |

### Combinaciones que no pasan

| Texto o elemento | Fondo | Ratio | Por eso |
| --- | --- | --- | --- |
| Lima | Blanco / gris sutil / verde claro | 1,7 / 1,6 / 1,6 | **Nunca como texto ni como indicador de foco** sobre claro: solo subrayado, figuras, ilustraciones y fondos de botón (con texto verde oscuro encima) |
| Amarillo | Blanco | 1,4 | Nunca como texto sobre claro |
| Gris medio | Blanco / gris sutil | 2,3 / 2,1 | Nada que haya que leer sobre claro |
| Gris oscuro | Verde oscuro / lima | 2,7 / 3,1 | Sobre oscuro el apoyo va en gris medio; sobre lima, todo en verde oscuro |
| Rosa | Verde oscuro / lima | 3,6 / 2,3 | El manuscrito sobre oscuro va en lima o amarillo; sobre lima, en verde oscuro |
| Negro | Verde oscuro | 1,2 | Sobre oscuro, todo en claro |
| Gris claro | Blanco | 1,6 | Solo líneas y divisores decorativos; el borde de un campo o control va en verde oscuro |

> El Figma muestra el "Callout" en lima sobre fondo claro. Con 1,7:1 no se lee, así que sobre claro el manuscrito va en **rosa** (como en la web y en las slides). Ver `decisiones.md`, punto 2.
>
> La lámina "Anterior / Nuevo" del Figma dice que el nuevo lima "admite texto sobre fondo blanco". No es así: 1,7:1 está muy por debajo de 3:1. Lo que sí admite es **texto verde oscuro encima** (8,3:1), algo que el lima antiguo `#ABF600` también permitía. Ver `decisiones.md`, punto 17.

## Errores del Figma en los valores

Los colores que pinta el Figma coinciden con los hex de esta guía (comprobado en los rellenos del PDF). Hay tres despistes de rotulación que no cambian nada:

- **Gris oscuro**: la ficha dice `RGB 92 102 105`, pero el relleno y el HSL (160 10 40) son `#5C7069` = **RGB 92 112 105**. Vale el hex.
- **Nombres de los neutros**: la ficha de neutros los llama negro, gris oscuro, medio, claro y sutil; la lámina de proporción, "neutral oscuro, medio, suave y claro". Son los mismos cuatro grises (`#5C7069`, `#9DAFA9`, `#C7D1CE`, `#F4F6F5`); en THC se usan los nombres de la ficha.
- **Verde claro distinto en la última página**: la última lámina de proporción del PDF pinta el verde claro como `#F4FAF1`. Es un boceto; vale `#EAFFBF`.

## Degradados y efectos

- Sin degradados de color entre colores de marca, sin efectos de cristal ni brillos.
- Se permite un **overlay de verde oscuro** sobre fotos de fondo (opacidad 70–85 %) para poner texto encima.
- Las sombras, si las hay, son sólidas y del color de marca (ver `06-elementos-graficos.md`).
