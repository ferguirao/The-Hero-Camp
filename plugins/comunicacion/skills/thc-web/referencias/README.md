# Referencias de la web de The Hero Camp

Capturas de la web real (`the-hero-camp-website`) y de sus mockups de diseño. Son el listón de calidad de `thc-web`: antes de maquetar, elige la página que más se parezca a lo que te piden y adapta su estructura. Si el encargo no se parece a ninguna (una cuenta atrás, una página de una sola idea), las capturas siguen marcando el acabado de cada recurso, pero la estructura sale del contenido (camino B de `SKILL.md`). La plantilla (`plantillas/pagina.html`) da el código; estas capturas enseñan cómo debe quedar.

- `paginas/`: páginas enteras, `-escritorio.jpg` (1280 px, reducida a 960) y `-movil.jpg` (390 px).
- `secciones/`: cada sección recortada, a 1280 px. El prefijo dice de qué página sale.
- `no/`: errores que ya han salido (ver `SKILL.md`).

Se regeneran con `scripts/capturar-referencias-web.py` (en la raíz del repositorio). Las fotos y los retratos son de la web y de personas reales: sirven de referencia, no se copian a piezas nuevas (`marca/guia/decisiones.md`).

## Páginas principales

Son las cuatro con más variedad de contenidos. Empieza por una de ellas.

### Inicio · `paginas/inicio-*`

Para: landing de una marca o de una oferta con varios productos, una portada general.

| Sección | Fondo | Recurso visual | Recorte |
| --- | --- | --- | --- |
| Franja de aviso y cabecera | Amarillo / blanco | Contacto en lima como único primario | `inicio-cabecera-y-franja` |
| Hero partido | Gris sutil | Muro de retratos con nombre y empresa, tres pruebas con cifra | `inicio-hero-muro-retratos` |
| Oferta | Verde oscuro | Filtros en chips, cuatro tarjetas con foto, fecha, pegatina y precio | `inicio-oferta-tarjetas-oscuro` |
| Método | Gris sutil | Tres pasos numerados en tarjetas con foto pequeña | `inicio-metodo-pasos-con-foto` |
| Cifras | Lima | Cuatro cifras grandes separadas por líneas de 2 px | `inicio-banda-cifras` |
| Formadores | Gris sutil | Carrusel de retratos con etiqueta de empresa | `inicio-personas-carrusel` |
| Empresas | Verde oscuro | Pestañas verticales, cita en tarjeta blanca y foto | `inicio-casos-pestanas-cita` |
| Eventos | Gris sutil | Tres tarjetas con cartel, fecha y descripción | `inicio-eventos-tarjetas` |
| Preguntas | Blanco | Título a la izquierda, acordeón a la derecha | `inicio-preguntas-acordeon` |
| Contacto | Verde claro | Pestañas Escuela/Empresa y tres datos de contacto en cajas | `inicio-contacto-pestanas` |
| Pie | Verde oscuro | Boletín, cuatro columnas y la marca en grande de fondo | `pie` |

Cada sección abre con manuscrito y un titular con una expresión subrayada o en lima, y ninguna repite el recurso de la anterior.

### Curso · `paginas/curso-*`

Para: ficha de un programa, un producto o un servicio concreto que se compra o se solicita.

| Sección | Recurso visual | Recorte |
| --- | --- | --- |
| Hero centrado | Chips con los datos clave, titular subrayado, dos botones y fila de caras | `curso-hero-centrado` |
| Subnavegación | Enlaces a las secciones de la página, con la actual subrayada | `curso-subnavegacion` |
| Temario | Acordeón a la izquierda; tarjeta de precio fija a la derecha, oscura y con pegatina | `curso-temario-con-precio-fijo` |
| Formadores | Rejilla de retratos con pegatina de empresa | `curso-formadores-pegatina` |
| Cómo entrenamos | Tarjetas con icono y una línea | `curso-como-entrenamos` |
| Para quién es | Dos columnas: "es para ti" en verde claro y "quizás no" en blanco | `curso-para-ti-no-para-ti` |
| Certificado | El certificado dibujado como pieza | `curso-certificado` |
| Reseñas | Verde oscuro, tres tarjetas con estrellas y nombre | `curso-resenas-oscuro` |
| Contacto | Pestañas, agenda de llamada y datos en cajas sobre verde claro | `curso-contacto` |

Entre bloques se repite una franja oscura "Descarga el programa completo" con el botón lima.

### Empresas · `paginas/empresas-*`

Para: una oferta B2B, un servicio a medida, una página de "trabaja con nosotros".

| Sección | Recurso visual | Recorte |
| --- | --- | --- |
| Hero con vídeo | Texto a la izquierda, vídeo con borde y sombra a la derecha | `empresas-hero-video` |
| Muro de logos | Dos filas de tarjetas de cliente en blanco, verde claro, verde oscuro y foto | `empresas-muro-logos` |
| Cómo lo hacemos | Título centrado y tres tarjetas con foto grande | `empresas-circulo-transformacion` |
| Servicios | Tarjetas anchas que alternan foto a la derecha y a la izquierda, con chips | `empresas-servicios` |
| Equipo | Verde oscuro, título centrado con la expresión en caja lima | `empresas-equipo-oscuro` |
| Casos | Pestañas por cliente y tarjeta con resultado y foto | `empresas-casos` |
| Contacto | Agenda de llamada y datos de contacto sobre verde claro | `empresas-contacto` |

La foto del edificio de `empresas-servicios` es de stock y la guía la pone como ejemplo de lo que no se usa (`marca/fotografia/no-stock-edificio.jpg`): imita la estructura, no esa foto.

### Blog · `paginas/blog-*`

Para: una portada de contenidos, recursos o novedades.

| Sección | Recurso visual | Recorte |
| --- | --- | --- |
| Cabecera | Titular centrado con la expresión en caja lima, entradilla y suscripción | `blog-cabecera` |
| Destacado | Artículo grande con foto, categoría, título y autor | `blog-destacado` |
| Archivo | Pestañas y filtros, rejilla de tarjetas y columna lateral con boletín y categorías | `blog-archivo` |

## Otras páginas

| Página | Para | Notas |
| --- | --- | --- |
| `quienes-somos` | Equipo, sobre nosotros, una persona | Hero con foto B/N recortada en forma de flecha; rejillas de retratos en círculo sobre verde claro (`quienes-somos-hero-foto-recortada`) |
| `contacto` | Contacto | Mensaje centrado, elección de intención, bloque operativo |
| `articulo` | Post o texto largo | Columna de lectura de unos 720 px, byline y metadatos agrupados |
| `evento` | Evento, webinar, summit | Mockup de diseño: hero partido con cartel, banda oscura de cifras, sesiones numeradas con cartel, personas y panel de acceso |
| `recurso` | Guía o descarga | Mockup de diseño: hero partido con portada del recurso, índice en rejilla y panel de descarga |
| `entrega` | Contenido de un curso, lecciones | Mockup de diseño: navegación de módulos sobria |

## Lo que no se copia de estas capturas

La marca manda sobre la web (`marca/DESIGN.md`). En las capturas hay tres cosas que la guía ya no permite:

- Pegatinas giradas (precio del curso, "Lo último" del blog, "Para llevar a la práctica" del recurso): en THC ningún texto se gira.
- La foto de stock del edificio.
- Huecos marcados como pendientes (`[PENDIENTE…]`, "no está disponible"): son contenido por migrar, no un patrón.
