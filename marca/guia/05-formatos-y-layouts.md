# 5. Formatos y layouts

> Los layouts salen de los ejemplos del Figma (`referencias/07-ejemplo-*`). Los tamaños por formato no están en el Figma; están decididos así: la escala del Figma multiplicada por un factor por formato (`decisiones.md`).

Esta guía no depende del soporte: los mismos layouts sirven para una slide, un post, una cabecera web o la portada de un PDF. Cambia el lienzo; la lógica es la misma.

## Formatos y escala

Multiplica la escala base (`03-tipografia.md`) y el espaciado (`04-espaciado-y-reticula.md`) por el factor del formato.

| Formato | Lienzo | Factor | Body | Titular de contenido (H2) / portada (H1–Display) | Margen |
| --- | --- | --- | --- | --- | --- |
| Web / email, escritorio | fluido (email 600 px) | ×1 | 16–18 px | 40 / 66–80 px | 20–64 px |
| Web, móvil (≤ 760 px) | 375–760 px | solo titulares (`03-tipografia.md`) | 16–18 px | 32 / 40–44 px | 20–24 px |
| Slide | 1920 × 1080 (16:9) | ×2 | 32 px | 80 / 132–160 px | 120 / 96 px |
| Post cuadrado | 1080 × 1080 | ×2,25 | 36 px | 90 / 148 px | 88 px |
| Post vertical / carrusel | 1080 × 1350 (4:5) | ×2,25 | 36 px | 90 / 148 px | 88 px |
| Story / reel | 1080 × 1920 (9:16) | ×2,25 | 36 px | 90 / 148 px | 88 px laterales, 250 px arriba y abajo libres |
| Banner LinkedIn | 1584 × 396 | ×1,5 | — | 60 / 99 px | 64 px |
| Documento A4 | 210 × 297 mm | — | 10,5 pt | 20 / 32 pt | 20 mm |
| Miniatura vídeo | 1280 × 720 | ×1,5 | — | 60 / 99 px | 64 px |

- En redes, el texto mínimo legible en móvil es ~32 px sobre lienzo de 1080.
- En redes, el H1 ×2,25 (148 px) solo cabe en titulares de dos o tres palabras; con más texto, el titular va en H2 (90 px).
- Un formato pequeño no es un formato grande encogido: quita elementos antes que reducir tamaños.

## Layouts

Cada layout lleva el logo y el kicker en posiciones fijas. Elige el layout por **lo que tiene que hacer la pieza**, no por variar.

### Portada oscura
Para abrir algo importante (curso, sesión, campaña).
- Fondo verde oscuro (o foto con overlay verde oscuro).
- Abajo a la izquierda: kicker (Overline en lima o H6 en gris medio), un trazo corto lima o rosa encima, y el título en DM Sans blanco.
- Logo (símbolo o apilado pequeño) arriba a la derecha.
- Opcional: un garabato grande en lima en la mitad derecha.
- Ejemplo: `referencias/07-ejemplo-portada-oscura.jpg`, `00-portada-rebranding.jpg`.

### Portada clara
Para lo mismo cuando la serie es clara o el contenido es más cercano.
- Fondo blanco o verde claro (el rosa muy claro que prueba el Figma está fuera de la paleta: `decisiones.md`).
- Título en verde oscuro abajo a la izquierda, kicker en rosa o gris oscuro.
- Un garabato (flecha) en verde oscuro o lima arriba a la derecha; o una ilustración de línea (`ilustraciones/linea/`: persona saliendo de la caja o sol a la derecha, rizo con flecha encima del kicker; `08-ilustraciones.md`).
- Ejemplo: `07-ejemplo-portada-clara.jpg`, `07-ejemplo-portada-ilustracion.jpg`, `08-linea-*.jpg`.

### Apertura de capítulo
Para numerar partes de algo largo.
- Fondo verde oscuro o negro de marca. Abajo a la izquierda, número y título pequeños ("04. Recursos visuales"); el resto vacío.
- Ejemplo: `07-ejemplo-apertura-capitulo.jpg`.

### Separador
El momento fuerte de la marca: cambia de ritmo.
- Fondo lima (o rosa, o foto con overlay). Título grande en verde oscuro (blanco sobre rosa), abajo a la izquierda, con número si es una secuencia.
- **Siempre** un garabato grande que sangra por una esquina, en verde oscuro, tanto sobre lima como sobre rosa.
- Ejemplo: `07-ejemplo-separador-lima.jpg`, `07-ejemplo-separador-rosa.jpg`, `07-ejemplo-separador-foto.jpg`.

### Contenido
La pieza de trabajo.
- Fondo blanco. Kicker o titular arriba a la izquierda; texto en columnas de la retícula; un bloque de color (verde claro o gris sutil) o una foto a la derecha si hace falta un apoyo visual.
- Como mucho un manuscrito y un garabato pequeño.
- Ejemplo: `07-ejemplo-contenido.jpg` (el bloque lila del ejemplo no es de la paleta: usa verde claro o gris sutil).

### Mensaje (una frase)
Para la idea que tiene que quedarse.
- Fondo verde oscuro o blanco. Una frase en H1/H2 centrada en vertical, la expresión clave en lima (sobre oscuro) o con subrayado lima (sobre claro). Nada más.

### Cita
- Fondo blanco. Contexto en DM Sans a la izquierda; la cita en Permanent Marker (rosa sobre claro), corta; imagen de apoyo (portada de libro, retrato) a la derecha con un destello.
- Ejemplo: `07-ejemplo-cita.jpg`.

### Persona (ponente, profesor, testimonio)
- Fondo verde oscuro (o negro de marca). Kicker "Nos acompañará"; nombre en DM Sans blanco grande o en Permanent Marker lima; rol en H6 gris medio; dos líneas de bio.
- Retrato en blanco y negro con un marco dibujado a mano y un garabato (rayo) en lima o rosa.
- Ejemplo: `07-ejemplo-ponente.jpg`.

### Cifras
- Banda lima o tarjetas sobre blanco; cifra grande en DM Sans 700 verde oscuro, etiqueta debajo en Body M. Tres o cuatro cifras como mucho.

## Reglas comunes

- Un layout = una intención. Si una pieza necesita dos, son dos piezas.
- Nunca dos fondos oscuros seguidos en una secuencia (slides, secciones web, carrusel): alterna con claro.
- El logo aparece una vez por pieza y en la misma posición en toda la serie.
