# 9. Fotografía

> Fotos de ejemplo en `fotografia/`.

Capturamos la verdad del proceso y el factor humano que impulsa cada decisión de producto.

**Láminas de esta sección**

| Lámina | Qué enseña |
| --- | --- |
| `ejemplos/fotografia-tratamiento.png` | Los seis tratamientos, encuadre y recorte, y errores de tratamiento |
| `ejemplos/imagenes-en-composicion.png` | Los seis patrones básicos de foto en una pieza y lo que no se hace |
| `ejemplos/fotografia-layouts.png` | Los layouts por formato (slides, web, email, redes) a sus proporciones reales |

## Tres estilos

| Estilo | Qué muestra | Para qué | Ejemplo |
| --- | --- | --- | --- |
| **Documental: learning in action** ("El oficio en vivo") | Aprendizaje y creación en tiempo real: debates, pizarras llenas, un equipo resolviendo un problema de producto | Aterrizar la metodología; mostrar la realidad sin filtros | `05-foto-documental.jpg` |
| **Retratos con actitud** ("Nuestros héroes") | Personas con criterio en momentos auténticos; miradas directas y gestos honestos | Autoridad y humanidad: profesores, alumnos, testimonios | `05-foto-retratos.jpg` |
| **Bodegones tácticos** ("The product craft") | Detalle de herramientas y objetos del oficio (portátil, libreta, café, post-its) con textura | Fondos y lienzos para intervenir con texto y garabatos | `05-foto-bodegones.jpg` |

### Cómo es cada estilo

| | Documental | Retrato | Bodegón |
| --- | --- | --- | --- |
| **Encuadre** | Plano medio o general; cámara a la altura de los ojos, dentro del grupo, no desde fuera. Algo en primer término (un hombro, una mesa) para meter al que mira | Plano medio corto (de pecho arriba) o medio (cintura). Mirada a cámara o a otra persona; cuerpo girado ¾ | Cenital (desde arriba) o a 45°. El objeto protagonista ocupa ≤ ⅓; el resto, superficie lisa |
| **Luz** | Natural de ventana o la de la sala, sin flash. Que se vea el sitio | Natural lateral y suave; fondo más claro u oscuro que la persona, sin ruido | Natural, lateral, con sombras marcadas que den textura |
| **Color** | Natural, algo cálido; blancos limpios | Natural; en B/N si va intervenido (marco, garabato, rejilla) | Natural en limpio; B/N casi siempre que se interviene |
| **Sujetos** | Personas haciendo algo (escribir en la pizarra, discutir, presentar). Pantallas y post-its con contenido real | Profesores, alumnos, invitados. Ropa de diario, gestos propios (risa, brazos cruzados, manos hablando) | Portátil, libreta, post-its, taza, tableta con wireframes. Nada de bombillas, piezas de puzle ni dianas |
| **Autenticidad** | Momentos sin posar; vale el desenfoque de movimiento si cuenta algo | Expresión real (mejor la segunda o tercera foto, cuando la persona se relaja). Sin retoque de piel | Objetos usados de verdad: tazas a medias, libreta escrita, cables |

## Criterios

- **Real antes que stock.** Fotos propias de sesiones, profesores y alumnos. Si hay que usar banco de imágenes, que no lo parezca: nada de apretones de manos, gente señalando un portátil ni bombillas.
- **Personas reales reconocibles** solo con su permiso.
- **Diversidad real**: la de la comunidad (edad, género, origen). Que una rejilla no sea de un solo perfil.
- **Aire para el texto** si la foto lleva mensaje: una zona lisa o desenfocada.
- **Consistencia en una serie:** misma temperatura de color y mismo tratamiento.
- **Que diga algo:** si se puede quitar sin perder nada, sobra.
- **Resolución:** 1600 px en el lado largo; 2400 px si va a pantalla completa (tabla de medidas más abajo).

## Tratamientos

De menos a más intervenido. Lámina: `ejemplos/fotografia-tratamiento.png`.

| # | Tratamiento | Receta | Cuándo |
| --- | --- | --- | --- |
| 1 | **Color natural, algo cálido** | Blancos corregidos; temperatura +5 a +10 (un punto cálido); saturación como mucho +10; sin viñeta. CSS de vista previa: `filter: sepia(.12) saturate(1.05)` | Por defecto, cuando la foto va limpia al lado del texto |
| 2 | **Blanco y negro** | Desaturar al 100 % y contraste +10 % (negros profundos, blancos limpios). CSS: `filter: grayscale(1) contrast(1.1)` | Siempre que la foto lleve algo encima (velo, garabato, marco, caja) |
| 3 | **B/N con velo verde oscuro** | B/N + capa `#003133` al **78 %** (rango 70–85 %), modo normal. Más opaco cuanto más cargada esté la foto | Texto encima: portadas, separadores, mensajes, stories, bandas web |
| 4 | **B/N con caja de color** | B/N; el texto va en una caja lima o verde oscuro apoyada en una zona lisa; un garabato lima | Cuando la foto tiene zona lisa y no quieres apagarla con velo |
| 5 | **Silueta recortada** | Persona sin fondo (recorte limpio, sin halo), en B/N, sobre un color plano de marca. Garabatos detrás de la silueta | Portadas de carrusel, ponentes, campañas |
| 6 | **Recorte en círculo** | Retrato B/N recortado en círculo sobre un cuadrado de color (verde claro, lima o gris sutil) | Rejillas de personas, firmas |

### Recortes y máscaras

Solo estas formas:

- **Rectángulo recto** (por defecto). En el registro expresivo, con borde de 2 px verde oscuro y sombra sólida (`--borde`, `--sombra`); en el editorial, sin borde o con `--radio-editorial`.
- **Círculo**, solo para retratos de rejilla (patrón 6).
- **Silueta** de persona, solo para piezas con energía (patrón 8). El recorte tiene que ser limpio: pelo incluido, sin restos del fondo. Si no sale limpio, usa el rectángulo.
- Nada de hexágonos, blobs, máscaras con forma de letra o de garabato, ni marcos de polaroid.

### Overlays y color sobre la foto

- **El único velo es verde oscuro** (`#003133`, 70–85 %). No hay velos lima, rosa ni negros, ni degradados.
- Lima, rosa y amarillo entran **encima** de la foto como garabato, caja de texto o trazo, nunca como tinte.
- Sobre B/N claro, el garabato va en lima o verde oscuro; sobre B/N con velo, en lima o amarillo. Uno por foto, en zona lisa, sin tapar caras ni manos.

## Encuadre y recorte

Lámina: `ejemplos/fotografia-tratamiento.png` (fila "Encuadre").

- **Tercios.** Ojos o punto focal en el tercio superior; aire por encima de la cabeza.
- **Mirada hacia dentro.** La persona mira o se gira hacia el lado donde va el texto. Si mira hacia fuera, voltea la composición, no la foto (no se espeja una foto con texto o logos).
- **Recorta por articulaciones**: pecho, cintura, medio muslo. Nunca justo por el cuello, la muñeca, el codo o la rodilla.
- **Un punto focal, varios recortes.** Al llevar una foto a varios formatos (slide 16:9, post 4:5, story 9:16, email 2:1), decide primero el punto focal y mantenlo en el tercio superior en todos. En CSS, `object-fit: cover` con `object-position` al punto focal.
- **Zona lisa.** Si la foto va a llevar texto o garabato, localiza antes su zona lisa (pared, mesa, cielo). Sin zona lisa: velo o texto al lado.

## La imagen en la composición

Diez patrones. Del 1 al 6, lámina `ejemplos/imagenes-en-composicion.png`; del 7 al 10 y todos en sus formatos, `ejemplos/fotografia-layouts.png`.

| Patrón | Cómo | Cuándo | Referencia |
| --- | --- | --- | --- |
| **1. Foto a sangre con velo** | Foto en B/N, velo verde oscuro al 70–85 %, texto blanco y un acento en lima. Logo en lima | Portadas, separadores y mensajes con foto | `ejemplos/imagenes-en-composicion.png` |
| **2. Foto al lado del texto** | Mitad o tercio de la pieza, a sangre por su lado. Color natural. El texto va en la otra parte, sobre blanco | Contenido que la foto prueba: método, casos, testimonios | La web (bloques de método y empresas) |
| **3. Retrato B/N con marco dibujado** | Retrato en B/N sobre verde oscuro, marco a mano en lima o rosa algo torcido y un garabato (rayo, chispa). Nombre en manuscrito, una vez | Ponentes, profesores, invitados | `ejemplos/imagenes-en-composicion.png` |
| **4. Bodegón B/N intervenido** | Bodegón en B/N como lienzo; encima un garabato en lima y, si hace falta, un texto corto sobre una caja de color | Redes, fondos, piezas de campaña | `ejemplos/imagenes-en-composicion.png` |
| **5. Foto en tarjeta** | La foto dentro de la tarjeta, con el mismo borde de 2 px y sombra sólida. Proporción fija (16:10) para toda la rejilla | Web: programas, eventos, artículos | `11-elementos-web.md`, lámina `elementos-web.png` |
| **6. Retrato en círculo sobre color** | Retrato en B/N recortado en círculo, sobre un cuadrado de color de marca (verde claro, lima o gris sutil). Mismo encuadre para todos | Rejillas de equipo y profesores | La web (equipo) |
| **7. Pausa a sangre** | La foto sola, a sangre, en color natural, sin texto ni logo | Descanso o cambio de ritmo en un deck; como mucho una por bloque | Course-Builder, layout de pausa |
| **8. Silueta recortada con garabatos** | Persona recortada en B/N sobre lima o verde oscuro, apoyada en el borde inferior. Detrás, un garabato grande (bucles, rizos) que asoma por los lados y uno pequeño (chispas, rayo) cerca. Titular en la zona libre | Portadas de carrusel, ponentes con más energía que el patrón 3, campañas | Lámina `fotografia-layouts.png` (S4, R1) |
| **9. Mosaico** | Dos o tres fotos en rejilla: una protagonista (≥ 55 % del ancho) y una o dos de apoyo; medianil de la retícula; mismo tratamiento | Contar un ambiente o un evento (una edición, un offsite) | Lámina `fotografia-layouts.png` (S5) |
| **10. Foto enmarcada** | La foto dentro de la pieza, con el margen de la retícula alrededor, sobre blanco o gris sutil, y el texto debajo o al lado | Láminas interiores de carrusel, documentos, piezas donde la foto no debe dominar | Lámina `fotografia-layouts.png` (R2) |

### Reglas de composición

- **Una foto protagonista por pieza.** Si hay dos, una manda (más grande) y la otra acompaña. El mosaico (patrón 9) es la excepción y sigue la misma lógica: una manda.
- **El texto nunca compite con la foto**: va al lado, o encima con velo verde oscuro, o sobre una caja de color en una zona lisa. Nunca directamente sobre la zona con más detalle.
- **B/N cuando la foto lleva intervención** (velo, garabato, marco, texto, recorte de silueta o círculo). Color natural cuando la foto va limpia, al lado del texto.
- **Garabatos sobre foto**: uno, en lima (o rosa sobre B/N claro), en una zona lisa, sin tapar caras ni manos. En la silueta recortada pueden ser dos (uno grande detrás, uno pequeño cerca), y el grande va siempre por detrás de la persona.
- **Series**: mismo tratamiento y proporción en todas las fotos de una rejilla, un carrusel o un deck.
- **Ritmo**: en una secuencia, no más de dos piezas seguidas con foto a sangre; alterna con piezas de color plano o de contenido (`05-formatos-y-layouts.md`).

### Rejillas de fotos

- **Uniforme** (tarjetas, retratos): todas con la misma proporción, el mismo encuadre y la misma escala de cara. 3 o 4 por fila en escritorio; 1 (tarjetas) o 2 (retratos) en móvil.
- **Mosaico 1 + 2**: la protagonista a la izquierda o arriba; las dos de apoyo, del mismo tamaño entre sí.
- **Medianil** = el de la retícula del formato (24 px web; 32 px slide; 24 px redes). Sin bordes entre fotos salvo en el registro expresivo, donde cada foto lleva su borde de 2 px.
- **Máximo tres fotos** en una pieza que no sea una rejilla de personas o de tarjetas.

## Layouts por formato

Los patrones son los mismos en todos los lienzos; cambia la proporción de la foto. Lámina con todos a su tamaño real: `ejemplos/fotografia-layouts.png`.

### Slides (1920 × 1080, márgenes 120 / 96 px)

| Layout | Patrón | Foto | Tratamiento |
| --- | --- | --- | --- |
| S1 · A sangre con velo (portada, separador, mensaje) | 1 | 1920 × 1080 (16:9) | B/N + velo |
| S2 · Mitad foto, mitad texto | 2 | 960 × 1080 (8:9) | Color natural |
| S3 · Tercio de foto | 2 | 640 × 1080 (~3:5) | Color natural |
| S4 · Silueta recortada con garabatos (ponente) | 8 | silueta ~760 × 940, apoyada abajo | B/N sobre verde oscuro o lima |
| S5 · Mosaico 1 + 2 | 9 | 1120 × 1080 + 2 × 768 × 524, medianil 32 | Color natural |
| S6 · Pausa a sangre | 7 | 1920 × 1080 | Color natural |
| Persona con marco dibujado | 3 | retrato 1:1 o 4:5, ~560 px de alto | B/N |

### Web (contenedor 1240 px, registro expresivo)

| Layout | Patrón | Foto | Notas |
| --- | --- | --- | --- |
| W1 · Hero partido | 2 (con borde y sombra) | 4:5, ≥ 800 × 1000 | En móvil la foto pasa arriba a 4:3. Un garabato puede salir del marco |
| W2 · Banda a sangre con velo | 1 | 21:9, ≥ 2560 × 1097 | Una frase; como mucho un botón |
| W3 · Rejilla de tarjetas | 5 | 16:10, ≥ 800 × 500 | `.thc-tarjeta img` ya fija la proporción |
| W4 · Rejilla de retratos | 6 | 1:1, ≥ 480 × 480 | B/N; mismo encuadre |
| Bloque de método o caso | 2 | 4:3 o 1:1 a media columna | Color natural |
| Imagen para compartir (Open Graph) | 1 o 4 | 1200 × 630 (1,91:1) | Texto dentro del 80 % central |

### Email (600 px de ancho)

| Layout | Patrón | Foto | Notas |
| --- | --- | --- | --- |
| W5 · Cabecera | 1 | 600 × 300 (2:1), exportada a 1200 × 600 | Una sola foto por email. El texto importante también en HTML, no solo en la imagen |

### Redes (márgenes 88 px)

| Layout | Patrón | Lienzo | Notas |
| --- | --- | --- | --- |
| R1 · Portada de carrusel con silueta | 8 | 1080 × 1350 (4:5) | Titular arriba, silueta abajo |
| R2 · Lámina interior con foto enmarcada | 10 | 1080 × 1350; foto 904 × 740 | Color natural; texto debajo |
| R3 · Post de bodegón intervenido | 4 | 1080 × 1080 (1:1) | Caja con manuscrito en la zona lisa |
| R4 · Story con velo | 1 | 1080 × 1920 (9:16) | Nada importante en los 250 px de arriba ni de abajo |
| Retrato de ponente | 3 u 8 | 1080 × 1350 | Para anuncios de evento |
| Banner LinkedIn | 1 o 2 | 1584 × 396 | La foto en el tercio derecho; el avatar tapa el tercio izquierdo inferior |

### Documentos (A4)

- Foto enmarcada (patrón 10) o al lado del texto (patrón 2), a media página o a página completa en portadas (patrón 1). 300 ppp al tamaño impreso.

## Medidas por formato

| Proporción | Dónde | Tamaño de origen mínimo | Exportación |
| --- | --- | --- | --- |
| 16:9 | Slides a sangre, miniatura de vídeo | 2400 × 1350 | JPG 80 %, ≤ 400 KB |
| 8:9 / ~3:5 | Media y tercio de slide | 1200 × 1350 / 800 × 1350 | JPG 80 % |
| 21:9 | Banda web | 2560 × 1097 | WebP 75 %, ≤ 300 KB |
| 4:5 | Hero web, carrusel, retrato | 1080 × 1350 (web: 800 × 1000) | WebP (web) o JPG (redes) |
| 16:10 | Tarjetas web | 800 × 500 | WebP 75 %, ≤ 120 KB |
| 1:1 | Retratos de rejilla, post | 480 × 480 (rejilla), 1080 × 1080 (post) | WebP o PNG si es círculo con transparencia |
| 9:16 | Story, reel | 1080 × 1920 | JPG 85 % |
| 2:1 | Cabecera de email | 1200 × 600 | JPG 75 %, ≤ 200 KB |
| 1,91:1 | Open Graph | 1200 × 630 | JPG o PNG, ≤ 300 KB |
| Silueta | Recortes de persona | ≥ 1000 px de alto | PNG o WebP con transparencia |

- Guarda siempre el original sin tratar; el B/N, el velo y el recorte se aplican en la pieza (o en CSS) y no se queman en el archivo salvo en redes y email.
- Nombre de archivo en minúsculas y con guiones, con estilo y contenido: `documental-pizarra-discovery.jpg`, `retrato-gema-marin.jpg`.

## Encargar una sesión de fotos

Para un evento o una edición, pide como mínimo:

- **Documental**: 10–15 fotos del grupo trabajando (pizarra, post-its, debate, alguien presentando), en horizontal y en vertical, con alguna toma con zona lisa a un lado.
- **Retratos**: de cada profesor o invitado, un plano medio corto mirando a cámara y otro sin mirar, sobre fondo liso, con aire a los lados (para recortar en silueta o en círculo).
- **Bodegones**: 3–5 detalles cenitales de la mesa de trabajo con espacio libre.
- Formatos RAW o JPG a máxima resolución; consentimiento de imagen firmado de quien aparezca.

## Lo que no se hace

Láminas: `ejemplos/imagenes-en-composicion.png` (fila "Lo que no se hace") y `ejemplos/fotografia-tratamiento.png`.

- Stock genérico que no enseña ni personas ni oficio (edificios, aviones, apretones de manos, bombillas, puzles, dianas).
- Posados rígidos de banco de imágenes: grupos sonriendo a cámara alrededor de un portátil.
- Texto sobre una foto cargada sin velo.
- Tintes, duotonos o degradados de colores que no son de la marca; filtros de Instagram, viñetas, desenfoques artificiales. El único velo es verde oscuro y el único filtro, el B/N.
- Mezclar tratamientos en una serie (una foto en color, otra en B/N, otra virada).
- Fotos deformadas: se recortan, nunca se estiran.
- Esquinas redondeadas en el registro expresivo y sombras difuminadas en cualquiera.
- Máscaras con formas que no sean rectángulo, círculo o silueta.
- Siluetas con halo o mal recortadas.
- Espejar una foto en la que hay texto, logos o una persona reconocible.

## Fotos de ejemplo

`fotografia/` tiene fotos sacadas de la web actual para ilustrar los patrones (ver su README). Sirven de ejemplo, no de banco de imágenes. La subcarpeta `fotografia/banco/` es distinta: son 18 fotos de Pexels con licencia y crédito, listas para piezas nuevas (ver "Banco de la marca").

## Fuentes de imágenes

- Propias (sesiones, eventos, retratos del equipo): primera opción. Los retratos del equipo están en la web (`the-hero-camp-website/public/assets/equipo-*.png`).
- Bancos con licencia clara: Pexels, Unsplash, Pixabay (las skills usan Pexels y Pixabay). Guarda autor, URL y licencia junto a la imagen. Los bancos que usan las skills son Pexels y Pixabay (siguiente sección).
- Nunca: Google Imágenes ni capturas de terceros.

## Banco de la marca

`fotografia/banco/` tiene 18 fotos de Pexels ya descargadas (1440 px, sin metadatos), con `indice.json` (escena, estilo, orientación, usos, personas, avisos) y `ORIGEN.md` (autor, enlace y licencia). Es la primera opción cuando no hay foto propia: funciona sin red ni clave, y también en las skills de claude.ai.

- Listar y elegir: `buscar-foto.py banco --uso pausa --orientacion vertical` (usos: `foto-mensaje`, `lado-foto`, `pausa`, `separador`, `fondo-textura`, `hero-web`). Copiar a la pieza con su crédito: `buscar-foto.py usar NOMBRE --a assets/pausa.jpg`.
- Las marcadas `revisar` no se usan sin decirle a la persona por qué dudamos; los `avisos` de cada foto se respetan (texto legible, marcas, personas reconocibles).
- Valen las mismas reglas de abajo: ambiente y concepto, nunca retrato ni foto de una sesión de THC, tratamiento B/N o velo, crédito en la pieza.
- Ampliarlo: añade la foto a la carpeta, una entrada en `indice.json` y una línea en `ORIGEN.md`. Cada foto pesa unos 100 KB y va dentro de los zips de `thc-estilos` y `thc-web`.

## Fotos de banco con Pexels y Pixabay

Si ninguna del banco de la marca encaja, las skills pueden buscar y descargar fotos con `buscar-foto.py` (junto al `SKILL.md` de `thc-estilos`). Lo de "Real antes que stock" y "Lo que no se hace" sigue valiendo: el banco completa, no sustituye. Las fuentes son Pexels (por defecto) y Pixabay; Unsplash se descartó (decisión 31).

**Cuándo sí.** La pieza gana con una foto y no hay una propia que encaje: ambiente y concepto (una mesa de trabajo, una pizarra con notas, manos escribiendo, un cuaderno junto al portátil, un lugar, un detalle). Encaja con el estilo documental y con el bodegón. Se prefieren fotos sin rostro, de espaldas o solo de manos.

**Cuándo no.**
- Como retrato o foto de personas concretas: equipo, alumnos, ponentes, clientes. Esas son propias o no hay foto (nombre como titular, ver `thc-web` y `thc-presentaciones`).
- Como foto de un evento o sesión de THC: una foto de banco nunca se presenta como lo que no es. En un caso de cliente, la sesión se cuenta con fotos de la sesión.
- Una persona de banco con cara visible no se usa como si fuera de THC ni se le pone nombre.
- Lo ya prohibido arriba: edificios, aviones, apretones de manos, bombillas, puzles, dianas, grupos posando.

**Cómo se busca.**
- Consulta concreta y en inglés, describiendo la escena como un documental: `hands writing on whiteboard with sticky notes`, `open notebook and laptop on wooden desk, natural light`. Sin conceptos abstractos (`innovation`, `teamwork`), que devuelven justo el stock genérico que la marca no quiere.
- Orientación por formato: `landscape` en slides, hero y tarjetas de web; `portrait` en redes 4:5 y 9:16; `squarish` en 1:1. Se piden 6 y se elige por luz natural, color natural, encuadre limpio, sin logos ni texto legible; se mira cómo queda ya colocada en la pieza.
- Tratamiento y composición, los de esta guía: B/N si lleva algo encima, velo verde oscuro al 78 % si lleva texto, proporción de "Layouts por formato". Se aplican con CSS sobre la imagen guardada.

**Descarga y crédito.**
- La foto elegida se descarga con `buscar-foto.py descargar` a la carpeta de assets de la pieza (el archivo, no un enlace a la biblioteca: Pixabay no permite el hotlinking permanente y así la pieza se exporta sin red). El script apunta autor, URL, licencia y fecha en `ORIGEN.md`, junto al archivo.
- La pieza lleva el crédito (`Foto de NOMBRE en Pexels`, con un enlace visible a la biblioteca; Pexels lo exige y Pixabay pide indicar de dónde salen): en web, en el pie; en slides, en la slide final o en las notas; en carruseles, en el texto del post; en email, en el pie.

**Las claves.** Cada biblioteca da una clave gratuita: `PEXELS_API_KEY` (pexels.com/api) y `PIXABAY_KEY` (pixabay.com/api/docs). Es solo para cuando ninguna del banco encaja. Las aporta quien usa la skill, como variables de entorno; no van en el repo, ni en un archivo que se suba, ni en el código de la pieza. Sin clave, o sin acceso a la red (las skills en claude.ai pueden tener la red restringida), se sigue sin foto como antes y se dice al entregar qué fotos faltan y por qué.
