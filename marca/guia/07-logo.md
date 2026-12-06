# 7. Logo

> Archivos en `logos/`. SVG del logo apilado: antigua skill `thc-marca` (repo The-Hero-Camp). PNG: Course-Builder (`compartido/marca/logo`). Símbolo SVG: web (`BrandMark.astro`).

## Piezas

- **Símbolo:** dos picos unidos (la "M" de la montaña / el campamento).
- **Wordmark:** "HERO CAMP" con letras escalonadas.

## Versiones

| Versión | Cómo es | Uso | SVG | PNG |
| --- | --- | --- | --- | --- |
| Apilado | Símbolo encima de "HERO / CAMP" en dos líneas escalonadas | Portadas, cierres, avatares, piezas grandes | `svg/logo-apilado-{lima,verde-oscuro,blanco,currentcolor}.svg` | `png/logo-apilado-{negro,blanco}.png` |
| Símbolo arriba | Símbolo encima de "HERO CAMP" en una línea | Portadas anchas | — | `png/logo-simbolo-arriba-{negro,blanco}.png` |
| Horizontal | Símbolo a la izquierda y "HERO CAMP" en una línea | Pies, cabeceras, firmas de email | — | `png/logo-horizontal-{negro,blanco}.png` |
| Símbolo | Solo el símbolo | Esquina de slides y piezas de una serie, favicon, perfil | `svg/simbolo-{lima,verde-oscuro,blanco,currentcolor}.svg` | `png/simbolo-{negro,blanco}.png` |

- Usa SVG siempre que puedas. Los PNG solo existen en negro y blanco: para otro color, úsalos como máscara (CSS `mask-image`) o pide el SVG.
- `currentcolor` toma el color del texto donde se inserta: es el que hay que usar en HTML.
- En la web el símbolo va acompañado de "The Hero / **Camp**" en DM Sans (500/700) al lado, en dos líneas. Esa composición es de la cabecera web; fuera de ella usa las versiones de arriba.

## Color según el fondo

| Fondo | Logo |
| --- | --- |
| Blanco, gris sutil, verde claro | Verde oscuro (o lima si la pieza es expresiva y el logo es grande) |
| Verde oscuro | Lima o blanco |
| Lima | Verde oscuro |
| Rosa / foto | Blanco |

## Espacio y tamaño (propuesta)

- **Zona libre:** alrededor del logo, como mínimo la mitad de la altura del símbolo. Nada entra ahí (texto, bordes, garabatos).
- **Tamaño mínimo:** símbolo 24 px de ancho en pantalla (8 mm impreso); apilado 80 px (20 mm).
- **Posición:** arriba a la derecha o abajo a la derecha, siempre la misma en una serie.

## No

- No escribas "The Hero Camp" como logo en texto: usa siempre el archivo.
- No cambies proporciones, no lo gires, no le pongas sombra ni contorno.
- No lo pongas en colores fuera de la tabla (gris, negro puro, amarillo).
- La corona dibujada sobre el logo (`referencias/00-portada-rebranding.jpg`) es un recurso de piezas especiales, no parte del logo.
