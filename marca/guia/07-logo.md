# 7. Logo

> Fuente: Figma "THC - Website", págs. 7-27 (logo y portadas de prueba) y todas las portadas donde aparece (`referencias/07-logo-*.jpg`). Archivos en `logos/`. Lámina: `ejemplos/logo.png`.

![Versiones, color por fondo, zona libre, tamaños y usos incorrectos](../ejemplos/logo.png)

## Piezas

- **Símbolo:** dos picos unidos (la "M" de la montaña / el campamento).
- **Wordmark:** "HERO CAMP" con letras escalonadas (cada letra a una altura distinta). No se recompone con una fuente: es parte del dibujo.

## Versiones

| Versión | Cómo es | Uso | Figma |
| --- | --- | --- | --- |
| **Apilado** | Símbolo encima de "HERO / CAMP" en dos líneas | Portadas, cierres, avatares, piezas grandes. Es la versión principal: la que usa el Figma en todas las portadas | págs. 10-11 (`referencias/07-logo-apilado-lima.jpg`, `07-logo-apilado-verde-oscuro.jpg`) |
| **Símbolo arriba** | Símbolo encima de "HERO CAMP" en una línea | Portadas anchas, cabeceras de documento | — (viene de Course-Builder) |
| **Horizontal** | Símbolo a la izquierda y "HERO CAMP" en una línea | Pies, cabeceras web, firmas de email, cualquier hueco bajo y ancho | — (viene de Course-Builder) |
| **Símbolo** | Solo el símbolo | Esquina de slides de una serie, marca de agua de separador, favicon, perfil | págs. 12, 25-27 (`07-logo-simbolo.jpg`, `07-logo-simbolo-pildora.jpg`) |

Elige por el hueco: alto y estrecho → apilado; ancho → símbolo arriba; bajo y ancho → horizontal; muy pequeño o repetido en una serie → símbolo.

En la web, el símbolo va acompañado de "The Hero / **Camp**" en DM Sans (500/700) en dos líneas. Esa composición es solo de la cabecera web; fuera de ella usa las versiones de arriba.

## Archivos disponibles

| Versión | SVG (`logos/svg/`) | PNG (`logos/png/`) |
| --- | --- | --- |
| Apilado | `logo-apilado-{verde-oscuro,lima,blanco,currentcolor,bicolor-claro,bicolor-oscuro}.svg` | `logo-apilado-{negro,blanco}.png` |
| Símbolo arriba | `logo-simbolo-arriba-{verde-oscuro,lima,blanco,currentcolor,bicolor-claro,bicolor-oscuro}.svg` | `logo-simbolo-arriba-{negro,blanco}.png` |
| Horizontal | `logo-horizontal-{verde-oscuro,lima,blanco,currentcolor,bicolor-claro,bicolor-oscuro}.svg` | `logo-horizontal-{negro,blanco}.png` |
| Símbolo | `simbolo-{verde-oscuro,lima,blanco,currentcolor}.svg` | `simbolo-{negro,blanco}.png` |

- **Usa SVG siempre que puedas.** `currentcolor` toma el color del texto donde se inserta: es el que hay que usar en HTML. Los PNG (negro y blanco) son para herramientas que no aceptan SVG.
- **Bicolor:** símbolo lima (`#98DA01`, el de la paleta; algunas láminas del Figma traen el lima antiguo `#ABF600`, que no se usa: `decisiones.md`, punto 27) y wordmark en verde oscuro (`bicolor-claro`, para fondos claros) o en blanco (`bicolor-oscuro`, para verde oscuro). Es como lo pinta el Figma en las portadas blancas (págs. 81-89) y verde oscuro (págs. 30, 34; `referencias/07-logo-bicolor-sobre-verde-oscuro.jpg`).
- **Origen:** apilado y símbolo, vectores del Figma (iguales que los de la web). Horizontal y símbolo arriba están **reconstruidos** a partir de las letras del apilado, colocadas sobre los PNG de Course-Builder (coinciden en más de un 98 % del área); valen para cualquier uso, pero si aparece el original del Figma, se sustituyen (`decisiones.md`, "Pendiente de Figma").

## Color según el fondo

| Fondo | Logo | Figma |
| --- | --- | --- |
| Blanco, gris sutil | Bicolor claro (símbolo lima + verde oscuro) o verde oscuro | págs. 81-89, 68 |
| Verde claro | Verde oscuro | pág. 62 |
| Verde oscuro | Bicolor oscuro (símbolo lima + blanco), lima o blanco | págs. 8, 10, 30, 34 |
| Lima | Verde oscuro | — |
| Rosa | Blanco | — |
| Foto (siempre con velo verde oscuro) | Blanco | pág. 55 |
| **Separador** lima o rosa | Solo el símbolo como marca de agua: verde oscuro al 14 % sobre lima, blanco al 14 % sobre rosa, arriba a la derecha | págs. 47-56 (`07-logo-simbolo-tonal-separador.jpg`) |

El Figma prueba también el logo con el símbolo en rosa o magenta y el wordmark en berenjena, sobre blanco y sobre morado (págs. 31-39, 82-90). Son la variante morada que se descartó (`decisiones.md`, punto 7): no se usan.

## Zona libre, tamaño y posición

- **Zona libre:** alrededor del logo, como mínimo la mitad de la altura del símbolo (½ S). Nada entra ahí (texto, bordes, garabatos, el borde de la pieza).
- **Tamaño mínimo:** apilado 80 px de ancho en pantalla (20 mm impreso); horizontal 120 px (30 mm); símbolo 24 px (8 mm). Por debajo de esos tamaños, usa el símbolo.
- **Tamaño de referencia:** en las portadas del Figma (1920×1080) el apilado mide 192 px de ancho (10 % del ancho de la pieza) y está a 100 px de los bordes; en portadas con titular grande baja a ~115 px (6 %). En los separadores, el símbolo mide ~137 px.
- **Posición:** arriba a la izquierda o arriba a la derecha (las dos aparecen en el Figma), y siempre la misma en toda la serie. Una vez por pieza.
- **Favicon y avatar:** el símbolo, nunca el apilado.

## Usos especiales

- **Corona:** el Figma dibuja una corona de garabato sobre el apilado en la portada del rebranding (pág. 8, `referencias/07-logo-con-corona.jpg`). Es un recurso para piezas especiales (lanzamientos, aniversarios), no parte del logo, y no se repite en una serie.
- **Píldora:** el símbolo dentro de una píldora verde oscuro (pág. 27, `07-logo-simbolo-pildora.jpg`) vale como avatar o sello. La píldora es verde oscuro con el símbolo en lima.

## Usos incorrectos

- No escribas "The Hero Camp" como logo en texto ni lo recompongas con una fuente: usa siempre el archivo.
- No cambies proporciones, no lo gires, no le pongas sombra, contorno, degradado ni efectos.
- No lo pongas en colores fuera de la tabla (gris, negro puro, amarillo, rosa, morado). El apilado entero en lima sobre blanco tampoco: sobre blanco, el lima solo va en el símbolo (bicolor).
- No lo pongas sobre una foto sin velo, ni sobre un fondo donde no contraste (blanco sobre lima, lima sobre verde claro).
- No muevas ni separes el símbolo del wordmark, ni cambies la posición de las letras.
- No lo metas dentro de un recuadro o un marco, salvo la píldora de arriba.
