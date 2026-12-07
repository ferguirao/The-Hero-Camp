# Rúbrica

Una pieza se juzga en dos partes. La parte A dice si cumple la marca; la parte B, si es buena. Una pieza puede pasar entera la parte A y no parecerse a The Hero Camp: por eso hacen falta las dos.

Se juzga siempre la pieza **renderizada** (capturas o PNG), con la pieza del listón que indica el caso al lado (`referencias.md`: la nueva web y la charla Voltron).

## Veredicto

| Veredicto | Condición |
| --- | --- |
| **Aprueba** | Todas las comprobaciones de A pasan, ningún criterio de B por debajo de 3 y ningún veto |
| **Aprueba con arreglos** | Como mucho dos fallos de A que se corrigen sin recomponer (un hex, un tamaño), y ningún criterio de B por debajo de 3 |
| **Suspende** | Cualquier veto, tres o más fallos de A, o algún criterio de B en 1 o 2 |

**Vetos** (suspenden la pieza sin mirar más):

- Texto que no se lee: contraste por debajo del mínimo de `marca/guia/02-color.md`, texto cortado o tapado.
- Un dato, cifra, nombre, cita o logo inventado que no esté marcado como hueco.
- El logo escrito como texto o redibujado.
- La pieza no responde al encargo (otra cosa distinta de lo pedido, o el formato equivocado).

## A. Comprobaciones objetivas

Pasa o no pasa. Todas se pueden medir sobre el HTML renderizado o la imagen; las marcadas con (auto) son las primeras que hay que automatizar.

| # | Comprobación | Cómo se mide |
| --- | --- | --- |
| A1 | Solo colores de la paleta (auto) | Los colores computados de texto, fondos y bordes están en `marca/tokens/tokens.json`. La única excepción es la del sticky que recoge `decisiones.md` |
| A2 | Las fuentes de marca están cargadas (auto) | El texto se pinta en DM Sans o Permanent Marker de verdad, no en la fuente de reserva. Se comprueba con las fuentes que el navegador ha usado, no con el `font-family` declarado |
| A3 | Contraste (auto) | Cada texto cumple la tabla de color por fondo de `guia/02-color.md`: nada oscuro sobre verde oscuro, lima nunca como texto sobre claro, rosa solo en el tamaño que admite la guía |
| A4 | Sin desbordes ni solapes (auto) | Ningún texto sale de su caja ni del lienzo, ninguna caja tapa a otra, ningún scroll horizontal en móvil |
| A5 | Escala tipográfica | Los tamaños y pesos son los de la escala de `guia/03-tipografia.md` multiplicados por el factor del formato; ningún peso fuera de los de marca |
| A6 | Permanent Marker con sus límites | En mayúsculas, corto, recto y uno por bloque, con los límites de `guia/03-tipografia.md` |
| A7 | Un solo registro | Expresivo o editorial según el formato (`guia/06-elementos-graficos.md`), sin mezclar; ninguna sombra difuminada ni degradado |
| A8 | Logo de archivo | Sale de `marca/logos/`, en la versión y el color que tocan al fondo, con su zona libre |
| A9 | Ningún texto girado | Solo giran los garabatos |
| A10 | Garabatos, ilustraciones e iconos de la librería | Ninguno dibujado nuevo; ilustraciones de línea sueltas, nunca enmarcadas; iconos solo del subconjunto de `marca/iconos/` |
| A11 | Recursos que existen | Ninguna imagen rota, ningún enlace a un archivo que no está, ninguna foto de las de `marca/fotografia/` usada como foto de la pieza |
| A12 | Huecos marcados | Los datos, nombres y textos que faltaban aparecen como hueco visible y salen en la lista de lo que falta al entregar. Las fotos que faltan no: la composición no les reserva un hueco gris y se piden al entregar (B7) |
| A13 | Web: un primario lima por vista | Además de Contacto en la cabecera |
| A14 | Web: móvil | A 390 px de ancho se lee todo, los titulares bajan a la escala móvil y nada se sale |
| A15 | Slides: nunca dos fondos oscuros seguidos | Mirando la hoja de contacto |
| A16 | Fotos de banco (si las hay) | Solo de ambiente o concepto, nunca como retrato o foto de equipo, alumnos, ponentes, clientes ni de una sesión de THC; descargadas a los assets de la pieza (no enlazadas a la biblioteca) con su `ORIGEN.md`, con el crédito `Foto de NOMBRE en Pexels` (o Pixabay) en la pieza (pie, última slide o texto del post). Si no había clave o red, la entrega lo dice y no hay huecos grises |

## B. Criterios de calidad

De 1 a 4. El 3 es "se puede entregar"; el 4 es "podría estar al lado de las piezas del listón sin desentonar" (la nueva web, la charla Voltron). Antes de poner la nota, escribe los defectos que ves.

### B1. Se reconoce como The Hero Camp

Tapa el logo: ¿se sabe de quién es?

| Nota | Descripción |
| --- | --- |
| 1 | Con otro logo valdría para cualquier empresa. Usa los colores pero no el lenguaje: tarjetas genéricas, sin trazo humano o solo trazo humano |
| 2 | Tiene elementos de marca sueltos (un subrayado lima, un manuscrito) sobre una composición que no es de THC |
| 3 | Se reconoce sin el logo: estructura seria con el trazo humano encima, fondos trabajando como dice la guía |
| 4 | Además, los dos polos están equilibrados en cada pantalla o slide y el trazo humano señala lo importante, no decora |

### B2. La forma sale del contenido

¿La composición es la que pide este encargo, o la de la plantilla con otro texto?

| Nota | Descripción |
| --- | --- |
| 1 | Es la plantilla o la referencia con el texto cambiado, con secciones que el encargo no pedía o rellenas de contenido inventado |
| 2 | Se han quitado secciones, pero las que quedan mantienen recursos que no encajan con lo que hay que contar (una rejilla para dos elementos, una lista para un proceso) |
| 3 | Cada sección o slide usa un recurso que corresponde a la forma de su contenido, y no sobra ninguna |
| 4 | Además hay una decisión de composición propia del encargo (qué es lo primero que se ve y por qué) que se sostiene en toda la pieza |

### B3. Jerarquía

¿Se sabe en dos segundos qué es lo más importante de cada pantalla o slide?

| Nota | Descripción |
| --- | --- |
| 1 | Varias cosas compiten con el mismo peso, o lo que domina es un elemento secundario |
| 2 | Hay un titular claro, pero el resto está plano: todo en negrita, todo del mismo tamaño o todo en cajas iguales |
| 3 | Un elemento domina, el segundo nivel se distingue y el texto de apoyo no compite |
| 4 | Además, la expresión destacada del titular es la que lleva el mensaje y el recorrido de lectura es el que conviene al encargo |

### B4. Aire y densidad

| Nota | Descripción |
| --- | --- |
| 1 | Apelotonado o pegado a los bordes, o al revés: huecos grandes sin intención (una columna vacía, media slide en blanco por falta de material) |
| 2 | Márgenes correctos pero espaciado irregular: bloques a distancias distintas sin motivo, títulos pegados a su contenido |
| 3 | Espaciado de la escala de la marca, mucho blanco y agrupación clara: lo que va junto está junto |
| 4 | Además, el blanco está usado para dar peso a lo importante |

### B5. Ritmo de la serie

Solo en piezas con varias pantallas, secciones o slides.

| Nota | Descripción |
| --- | --- |
| 1 | Todas las secciones o slides son iguales, o cada una va por su lado sin sistema |
| 2 | Hay alternancia de fondos, pero se repite el mismo recurso varias veces seguidas |
| 3 | Fondos alternos con su trabajo, ningún recurso repetido en dos seguidas y pausas donde el contenido cambia de tema |
| 4 | Además, la serie tiene un punto alto reconocible (la oferta, la cifra, el cierre) y lo demás lleva hacia él |

### B6. Texto

Se juzga con `marca/guia/12-voz-y-escritura.md`.

| Nota | Descripción |
| --- | --- |
| 1 | Frases que valdrían para cualquier empresa, palabras de la lista de las que no se usan o eslóganes en lugar de explicación |
| 2 | Texto correcto pero abstracto: titulares que nombran el tema en vez de afirmar algo |
| 3 | Titulares que afirman, con un nombre, un ejemplo o un número, y nada inventado |
| 4 | Además suena a una persona que sabe de producto hablando a otra, y cada texto tiene la longitud que le deja su sitio |

### B7. Imagen y recursos gráficos

| Nota | Descripción |
| --- | --- |
| 1 | Huecos de foto vacíos, una ilustración ocupando el sitio de una foto o iconos genéricos como único visual |
| 2 | Recursos correctos pero de relleno: un garabato en cada sección, iconos decorativos |
| 3 | Cada recurso gráfico tiene un motivo, y donde faltaba material la composición ha cambiado en vez de dejar el hueco |
| 4 | Además, el recurso principal de la pieza (la foto, el visual dibujado, la ilustración de línea) es lo que la hace memorable |

## Registro de una pieza

```
Caso:                 web-cuenta-atras
Skills:               1.5.0
Modelo generador:     …
Juez:                 …
Fallos de A:          A4 (el titular se sale a 390 px)
Vetos:                ninguno
B1 a B7:              3 · 2 · 3 · 3 · n/a · 3 · 2
Veredicto:            Suspende
Defectos:             (lista corta, con la sección o el número de slide)
```
