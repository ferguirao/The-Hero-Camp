# 8. Ilustraciones y garabatos

> Fuente: Figma, sección "04. Recursos visuales" (`referencias/04-*`). Librería en `ilustraciones/`, extraída del Figma en Course-Builder (`compartido/marca/ilustraciones`).

Reflejamos el rastro del pensamiento creativo y la impronta humana que transforma la estrategia en impacto real. Los garabatos son la parte "manos manchadas" de la marca: **acompañan o señalan; nunca dominan**.

## Qué hay

- `ilustraciones/*.svg`: 93 garabatos (flechas, rayos, corona, estrellas, nubes, corazones, espirales, planetas, avión de papel, calavera…). Vista general: `ilustraciones/_hoja-principal.png`.
- `ilustraciones/confeti/*.svg`: 12 texturas pequeñas (gotas, rayitas, puntos). Vista: `ilustraciones/_hoja-confeti.png`.
- `ilustraciones/indice.json`: cada pieza con `significado` (palabras clave), `roles` (acento, separador, portada, cierre, conector, énfasis, decoración, callout), `tamano` y proporción. **Se elige buscando aquí por lo que dice la pieza, no a ojo.**
- Todas son de un solo color (`fill="currentColor"`, verde oscuro por defecto) y se recolorean con CSS `color`, o en cualquier editor vectorial.

Las **ilustraciones de línea** del Figma (la persona saliendo de una caja, `referencias/07-ejemplo-portada-ilustracion.jpg`) no están en la librería: ver `decisiones-abiertas.md`.

## Cómo elegir

1. Saca la idea de la pieza en una palabra: avanzar, lanzar, riesgo, atasco, idea, liderazgo, ciclo, cierre…
2. Busca en `indice.json` por `significado` y `roles`. Ejemplos: lanzar o MVP → `avion-de-papel`; visión → `constelacion`; riesgo → `calavera`; atasco → `nube-con-lluvia`; iteración → `espiral-grande`; liderazgo → `corona`; feedback → `bocadillo-con-corazon`; observar → `ojo-con-pestanas`; energía o "hazlo" → `rayo-relleno`; cierre → `corazon-cometa`, `xoxo`, `carita-sonriente`.
3. Si ninguno encaja, **no pongas ninguno** o usa uno neutro de rol `acento` (destello, estrella, flecha). Un garabato que contradice el mensaje es peor que ninguno.
4. En una serie (deck, carrusel, campaña), no repitas el mismo salvo en el cierre que responde a la portada.

## Dónde van

| Pieza o layout | Garabato |
| --- | --- |
| Portada | Uno grande (30–35 % del ancho), esquina opuesta al título |
| Separador | **Siempre** uno grande que sangra por una esquina |
| Mensaje, callout, llamada a la acción | Opcional, pequeño (12–25 %) |
| Persona | El rayo junto al retrato |
| Cierre | Corazón, xoxo, carita |
| Contenido con foto, dato, diagrama o tabla | **No**: compite con la información |

## Reglas visuales

- **Uno por pieza** (por slide, por sección, por post). El confeti es textura: poco y con baja opacidad.
- **Tamaño:** nunca más del 40 % del ancho ni encima del título o del logo.
- **Color:** verde oscuro sobre lima o verde claro; lima sobre verde oscuro; lima o verde oscuro sobre blanco. Rosa y amarillo solo como detalle y con un significado fijo en toda la serie (por ejemplo, rosa = lo que no funciona).
- **Posición:** en las esquinas, sangrando si es grande. Que no tape texto.
- **Giro:** entre −10° y 10°.
- **Con foto:** un garabato encima de una foto (rayo, flecha, destello) en lima o blanco, pequeño, señalando el sujeto. Nunca tapando una cara.
- **Iconos ≠ garabatos:** si hace falta explicar una función o un estado, es un icono (`09-iconografia.md`); si hace falta emoción o énfasis, es un garabato.

## Licencia

El Figma enlaza como referencia The Doodle Library y Open Doodles. Antes de publicar la librería fuera de THC, confirma de dónde sale cada garabato y su licencia (`decisiones-abiertas.md`).
