# 8. Ilustraciones y garabatos

> Fuente: Figma, sección "04. Recursos visuales" (`referencias/04-*`). Librería en `ilustraciones/`, extraída del Figma en Course-Builder (`compartido/marca/ilustraciones`).

Reflejamos el rastro del pensamiento creativo y la impronta humana que transforma la estrategia en impacto real. Los garabatos son la parte "manos manchadas" de la marca: **acompañan o señalan; nunca dominan**.

## Tres familias

| Familia | Qué es | Carpeta | Dónde va |
| --- | --- | --- | --- |
| **Garabatos** | 93 dibujos pequeños de trazo relleno + 12 de confeti | `ilustraciones/`, `ilustraciones/confeti/` | Acentos en casi cualquier pieza (ver "Dónde van") |
| **Ilustraciones de línea** | 5 dibujos grandes de trazo continuo, protagonistas de una portada o un separador | `ilustraciones/linea/` | Solo portadas, separadores y cierres |
| **Garabatos de contorno** | 9 dibujos huecos de trazo doble (calavera, corona, rayo, trébol…) | `ilustraciones/contorno/` | Como un garabato, o en racimo en un separador |

Las tres están en `ilustraciones/indice.json` (campo `coleccion`: `principal`, `confeti`, `linea`, `contorno`).

## Qué hay

- `ilustraciones/*.svg`: 93 garabatos (flechas, rayos, corona, estrellas, nubes, corazones, espirales, planetas, avión de papel, calavera…). Vista general: `ilustraciones/_hoja-principal.png`.
- `ilustraciones/confeti/*.svg`: 12 texturas pequeñas (gotas, rayitas, puntos). Vista: `ilustraciones/_hoja-confeti.png`.
- `ilustraciones/indice.json`: cada pieza con `significado` (palabras clave), `roles` (acento, separador, portada, cierre, conector, énfasis, decoración, callout), `tamano` y proporción. **Se elige buscando aquí por lo que dice la pieza, no a ojo.**
- Todas son de un solo color (`fill="currentColor"`, verde oscuro por defecto) y se recolorean con CSS `color`, o en cualquier editor vectorial.

- `ilustraciones/linea/*.svg` y `ilustraciones/contorno/*.svg`: ver las dos secciones siguientes. Vista: `ilustraciones/_hoja-linea.png`.

![Ilustraciones de línea y garabatos de contorno](../ilustraciones/_hoja-linea.png)

## Ilustraciones de línea

Dibujos grandes de trazo continuo, en un solo color, que ocupan media pieza. Son la versión "protagonista" del trazo humano: donde un garabato acompaña, una ilustración de línea **es** la imagen de la pieza. En el Figma aparecen en las portadas (págs. 62-71 y 81-90) y en los separadores (págs. 49-50).

![Cómo se usan las ilustraciones de línea](../ejemplos/ilustraciones-de-linea.png)

| Ilustración | Archivo | Idea | Dónde y cómo (Figma) | Color |
| --- | --- | --- | --- | --- |
| Persona saliendo de la caja | `linea/persona-saliendo-de-la-caja.svg` | Salir de la zona de confort, transformarse, celebrar un logro | Portada blanca: a la derecha, 25–35 % del ancho, título abajo a la izquierda (`referencias/08-linea-persona-portada-derecha.jpg`); o grande, ~40 %, al lado de un titular a tres líneas con kicker manuscrito (`08-linea-persona-con-titular-grande.jpg`) | Verde oscuro (en el Figma, negro). Solo sobre blanco o gris sutil |
| Sol | `linea/sol.svg` | Energía, buen arranque, optimismo | Portada sobre verde claro: pequeño, ~20 % del ancho, arriba a la derecha (`08-linea-sol-verde-claro.jpg`). Portada blanca: enorme, recortado por el borde, como marca de agua al 10 % (`08-linea-sol-marca-de-agua.jpg`). O pequeño arriba a la izquierda, bajo el logo (`08-linea-sol-pequeno-degradado.jpg`) | Verde oscuro; marca de agua, verde oscuro al 10 % |
| Ovillo | `linea/ovillo.svg` | Un lío por desenredar: complejidad, priorizar | Separador lima: ~40 % del ancho, sangrando por la esquina superior derecha; título abajo a la izquierda (`08-linea-ovillo-separador-lima.jpg`) | Verde oscuro sobre lima; lima sobre verde oscuro |
| Collar de bucles | `linea/collar-de-bucles.svg` | Pasos, hitos, un calendario, iterar | Separador rosa: grande, sangrando por arriba a la derecha (`08-linea-collar-separador-rosa.jpg`) | Blanco o verde oscuro sobre rosa (el Figma usa un rosa claro fuera de paleta: `decisiones.md`, punto 12) |
| Rizo con flecha | `linea/rizo-con-flecha.svg` | Empezamos aquí, bajar a tierra, el siguiente paso | Portada blanca: pequeño, ~8 % del ancho, justo encima del kicker y apuntando al título (`08-linea-rizo-portada-blanca.jpg`) | Lima sobre blanco o verde oscuro |

**Reglas**

- **Una por pieza y nunca junto a un garabato grande.** Si hay ilustración de línea, el resto de la pieza es título, kicker y logo.
- **Solo en portadas, separadores y cierres.** Nunca en una pieza de contenido, con datos, foto o diagrama.
- **Tamaño:** grande (25–45 % del ancho) y en la mitad opuesta al título; puede sangrar por el borde (ovillo, collar, sol como marca de agua). El rizo con flecha es la excepción: pequeño, señalando el título.
- **En una serie,** la misma ilustración puede repetirse en la portada y el cierre; en los separadores, alterna ovillo y collar (o un garabato grande).
- **Sin giro, sin deformar, sin cambiar el grosor del trazo.** Escala proporcional.
- **Persona saliendo de la caja:** su interior es transparente en el SVG, así que va solo sobre blanco o gris sutil (sobre color o foto se ve el fondo a través de la camiseta y la caja). Es un **trazado provisional** del JPEG de 400 px del Figma: sirve hasta ~1000 px de ancho; para impresión grande hace falta el SVG original (`decisiones.md`, "Pendiente de Figma"). El JPEG original está al lado (`persona-saliendo-de-la-caja-original.jpg`).
- Las otras cuatro están extraídas en vector del propio PDF del Figma: se pueden usar a cualquier tamaño.

## Garabatos de contorno

Nueve dibujos de trazo doble (huecos por dentro), con más presencia que los garabatos de la librería principal. En el Figma aparecen juntos, como un **racimo**, en un separador rosa (pág. 56, `referencias/08-contorno-racimo-separador-rosa.jpg`; composición original en `contorno/_racimo.svg`), y la "Ee" suelta sobre una foto con velo (pág. 55, `08-linea-ee-sobre-foto.jpg`).

| Garabato | Archivo | Para decir |
| --- | --- | --- |
| Calavera | `contorno/calavera.svg` | Riesgo, lo que mata un producto |
| Torbellino | `contorno/torbellino.svg` | Caos, prisa |
| "Ee" manuscrita | `contorno/ee-manuscrita.svg` | Firma, toque personal |
| Trébol | `contorno/trebol.svg` | Suerte, apuesta, oportunidad |
| Corona | `contorno/corona.svg` | Liderazgo, lo mejor |
| Rayo | `contorno/rayo.svg` | Energía, acción |
| Flecha sinuosa | `contorno/flecha-sinuosa.svg` | Camino con rodeos, pivotar |
| Corazón doble | `contorno/corazon-doble.svg` | Comunidad, cuidado |
| Flecha triple | `contorno/flecha-triple.svg` | Avanzar, velocidad |

- **Sueltos,** siguen las reglas de los garabatos (uno por pieza, en una esquina, 12–25 % del ancho).
- **En racimo** (5–9 juntos, sin tocarse, en la mitad derecha) solo en un separador, sobre rosa o lima, en verde oscuro o negro de marca (`#1C2125`). Es la única excepción a "uno por pieza".
- **Sobre foto:** uno pequeño en lima, sobre el velo verde oscuro, junto al título (como la "Ee").
- No mezcles en la misma pieza garabatos de contorno con garabatos de la librería principal.

## Cómo elegir

0. ¿Es una portada, un separador o un cierre que necesita una imagen protagonista y no hay foto? Mira primero las **ilustraciones de línea**. Si no, sigue con los garabatos.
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
- **Iconos ≠ garabatos:** si hace falta explicar una función o un estado, es un icono (`10-iconografia.md`); si hace falta emoción o énfasis, es un garabato.

## Licencia

Los garabatos tienen licencia y se pueden usar en cualquier pieza de THC (confirmado por Fer, 5 dic 2026).

Las ilustraciones de línea y los garabatos de contorno salen del mismo Figma, pero su origen no está documentado: la página de librerías del Figma cita The Doodle Library y Open Doodles. Hasta que Jacobo confirme de dónde sale cada una, se usan solo en piezas de THC y no se redistribuyen sueltas (`decisiones.md`, "Pendiente de Figma").
