# Deck de referencia: «Cómo y cuándo construir un producto de productos»

Charla de Fer Guirao para líderes de producto (unos 45 minutos, 88 slides, noviembre de 2026). **Es la referencia absoluta de esta skill**, tanto en cómo se ve como en cómo se ordena el contenido. Antes de plantear un deck nuevo, mira las hojas y lee este archivo.

Qué hay en esta carpeta:

| Archivo | Qué es |
| --- | --- |
| `hojas/hoja-1.jpg` … `hoja-8.jpg` | Las 88 slides en hojas de contacto de 12, numeradas. Ábrelas primero |
| `slides/NNN.jpg` | Las 32 slides que mejor enseñan cada patrón, a 960 px |
| `secciones/*.md` | Cada slide con su frontmatter real (layout, clases) y el HTML que se renderizó. Es el «cómo se hizo» de cada slide. Son archivos grandes (hasta 120 KB): no los abras enteros, busca la slide con `grep -n "diapositiva N ·" secciones/*.md` y lee unas 8 líneas desde ahí |
| `estilos-charla.css` | El `style.css` de la charla: el vocabulario de clases que se usó encima del tema (frases, cajas de dato, stickies, foto a sangre, cierre…) |
| `estilos-slides.css` | Los `<style>` de cada slide y de los componentes dibujados (curvas, loops, journeys, árbol de usuarios), sin ámbito |

Las fotos, capturas y logos de terceros que salen en las hojas son de la charla original (uso interno). **No se copian a piezas nuevas**: se imita la composición, no el material.

## Cómo está ordenado el contenido

La charla responde a una pregunta y cada bloque abre con la pregunta que lo justifica:

| Bloque | Slides | Pregunta | Cómo empieza y cómo acaba |
| --- | --- | --- | --- |
| 0 · Intro | 1–12 | ¿Quién habla y por qué le importa esto? | Historia personal (los 80, Voltron) que se convierte en la metáfora de toda la charla (8 → 11) y acaba en la agenda (12) |
| 1 · Cuándo no basta | 13–41 | ¿Cuándo necesitamos otro producto? | Separador → foto a sangre con una idea («todo tiende a la entropía») → argumento con curvas y casos → pregunta (26) → método en tres pasos (29–33) → mensaje (34) → casos de lo contrario (37–41) |
| 2 · El segundo producto | 42–56 | ¿Cuándo sí construirlo? | Separador → pregunta (43) → tres casos (44) → caso propio en detalle (Plytix, 45–48; Landbot, 49–50) → resumen (51) → pregunta que abre el siguiente bloque (56) |
| 3 · Construir el Voltron | 57–76 | ¿Cómo se diseña un producto de productos? | Separador → idea (58) → pregunta (61) → método de 6 pasos numerados, cada paso con su ejemplo propio (62–73) → caso curioso (74–75) → mensaje (76) |
| 4 · Lo difícil | 77–86 | ¿Qué puede salir mal? | Separador → confesión con foto (78) → tres riesgos con caso cada uno (79–82) → error propio (83) → qué hacer (84) → síntesis (85) → cinco preguntas para el público (86) |
| 5 · Despedida | 87–88 | — | Foto a sangre con el cierre en texto (87) y «Gracias» sobrio con logos (88) |

Lo que hace que funcione:

- **Una metáfora que vuelve.** Voltron (cinco leones que forman un robot) aparece en la intro, da nombre a un bloque y cierra: el público siempre sabe dónde está.
- **Una pregunta abre cada bloque** (separador + slide de `pregunta` sobre verde claro) y la última slide del bloque prepara la siguiente.
- **Afirmación → prueba.** Cada título afirma algo; la slide siguiente lo demuestra con un caso, una curva o una cifra. Nunca hay una lista de conceptos sin un caso al lado.
- **Casos propios con nombre** (Landbot, Plytix) alternando con casos conocidos (Miro, Notion, Figma, HubSpot, Intercom, Grubhub). Cada caso propio va en dos tiempos: problema → solución.
- **Métodos numerados.** Tres pasos en el bloque 1, seis en el 3: el número va en el título con un círculo rosa y cada paso lleva su ejemplo inmediatamente después.
- **Ritmo.** Nunca hay más de tres slides seguidas que se parezcan. Fondo blanco por defecto; verde oscuro solo en separadores, mensajes y cierres; verde claro solo en preguntas; foto a sangre como pausa.
- **El cierre devuelve algo útil**: síntesis visual (85) y cinco preguntas que el público se lleva (86).

## Cómo se ve: los recursos y dónde están

| Recurso | Slides | Cómo se hace |
| --- | --- | --- |
| Portada oscura con garabato lima y logos abajo | 1 | `layout: portada`, `garabato: constelacion`, `class: portada-logos` |
| Persona: foto a un lado y lista con iconos | 2, 4 | `lado-foto` a la derecha al 52 %, `.lista-simple` con icono y manuscrito rosa |
| Foto a sangre que cuenta la metáfora | 7, 8, 14, 87 | `class: a-sangre` (o `foto-mensaje` con velo oscuro y frase con una palabra en lima) |
| Agenda numerada con números en marker | 12 | `p-titulo-fino` + lista con número en Permanent Marker y nota rosa abajo |
| Separador oscuro con garabato grande | 13, 42, 57, 77 | `layout: separador`, `color: oscuro`, número + título abajo a la izquierda, nudo lima (o lima + rosa) arriba |
| Curva dibujada con anotaciones a mano | 15, 16, 19, 20, 21, 60, 82 | SVG propio (componente `Curvas`): ejes finos en gris, área en verde claro, notas en Permanent Marker rosa |
| Tarjetas grises con icono | 18, 25, 35, 51, 70, 72 | `.p-grupo` + `.p-tarjeta` (`p-activa` para la única en verde claro) |
| Pregunta sobre verde claro con subrayado lima | 26, 43, 54, 56, 61 | `layout: pregunta`, `class: p-pregunta`, `<span class="p-resalte">` en 1–4 palabras |
| Caso: problema en rosa, consecuencia, captura | 37, 40, 45, 46, 80 | Logo arriba a la izquierda, cajas `.cajas-dato` (problema/consecuencia), captura real a la derecha |
| Loop dibujado con cuellos de botella | 30, 32, 33, 68, 79 | Componente `Loop`/`LoopLandbot`: nodos en cajas, flechas, marcas rosas donde se rompe, stickies con «?» |
| Árbol de usuarios | 31 | Componente `UsuariosSistema` |
| Journey de productos por etapas | 66, 67, 69, 71, 85 | Componente `Journey`: banda oscura con etapas en columnas y una barra de color por producto; relevos en rosa |
| Mensaje oscuro con lo clave en lima | 34, 76, 83 | `layout: mensaje` (con foto a la derecha en 76) |
| Stickies amarillos rectos | 10, 28, 33, 55 | `.stickies` / `.sticky` |
| Escalera o flujo con flechas | 48, 72, 73 | `.flujo` y `.escalera-miro` |
| Comparación en matriz o ejes | 50, 52 | `.miro` / ejes con etiquetas en gris |
| Cinco preguntas finales | 86 | Lista numerada en cajas gris sutil con número en círculo verde oscuro |
| Cierre sobrio | 88 | `class: cierre-sobrio`: «Gracias», nombre y logos separados por una línea |

## Las 88 slides

| Nº | Layout | Clase | Título (o qué es) |
| --- | --- | --- | --- |
| 1 | portada | portada-logos | Cómo y cuándo construir un producto de productos |
| 2 | lado-foto | | Nací en los **80** |
| 3 | contenido | | De programar en BASIC a los videojuegos (capturas) |
| 4 | lado-foto | | Aquella época **me marcó para siempre** |
| 5 | contenido | | Quién soy: foto, logos y fotos de equipo |
| 6 | contenido | | Voltron, el protagonista (foto recortada y nota a mano) |
| 7 | contenido | a-sangre | Foto a sangre: el niño y los leones |
| 8 | contenido | a-sangre | Foto a sangre: los leones forman el robot |
| 9 | contenido | p-titulo-fino | Como una estrategia **multiproducto** |
| 10 | contenido | | Stickies + dos imágenes con flecha |
| 11 | contenido | p-titulo-fino | La foto con etiquetas de producto (Landbot) |
| 12 | contenido | p-titulo-fino | ¿Pero de qué **hablaremos hoy**? |
| 13 | separador | | 1. ¿Cuándo necesitamos otro producto? |
| 14 | foto-mensaje | | Todo tiende a la entropía |
| 15 | contenido | p-titulo-fino | Conseguir product-market fit es muy difícil. **Perderlo, muy fácil.** |
| 16 | contenido | p-titulo-fino | Por eso nunca podemos dejar de **mejorar cada producto** |
| 17 | contenido | olas-ejemplos | Olas de crecimiento de Grubhub, Pinterest y Eventbrite |
| 18 | contenido | p-titulo-fino | Hay **tres formas** de mejorar un producto existente |
| 19 | contenido | p-titulo-fino | Pero a veces, incluso con PMF, **no somos capaces de crecer** |
| 20 | contenido | p-titulo-fino | En Landbot crecimos rápido… **hasta que nos empezó a costar crecer** |
| 21 | contenido | p-titulo-fino | Nuestra empresa necesita crecer más rápido, y **otros productos pueden ayudarnos** |
| 22 | lado-foto | | En los primeros años de internet, éxitos de **un único producto** |
| 23 | contenido | p-titulo-fino | Pero el mercado **ha madurado** |
| 24 | contenido | p-titulo-fino claude-full | Y hoy casi todas las IPO son **multiproducto** |
| 25 | contenido | p-titulo-fino | Y el crecimiento **se ha complicado** para muchos productos |
| 26 | pregunta | p-pregunta | Entonces, ¿cómo podemos saber si es el momento de construir otro producto? |
| 27 | contenido | | Cuando nuestro producto solo **no puede con la amenaza** |
| 28 | contenido | p-titulo-fino | Es decir, cuando tiene **carencias estructurales** |
| 29 | contenido | p-titulo-fino | Cómo identificar esas carencias (tres pasos) |
| 30 | contenido | p-titulo-fino | Modelo de **growth loop** |
| 31 | contenido | p-titulo-fino | Cada nuevo usuario **atrae orgánicamente** a más usuarios |
| 32 | contenido | p-titulo-fino arriba | **Cuellos de botella** en el loop |
| 33 | contenido | p-titulo-fino arriba | ¿Hay **margen de mejora** en el cuello de botella? |
| 34 | mensaje | | Si los cuellos de botella tienen **margen de mejora**… |
| 35 | contenido | p-titulo-fino | …nos centraremos en **expandir el valor del producto** |
| 36 | contenido | solo-titulo | A esto le llamamos **«product-market-fit expansion»** |
| 37 | lado-foto | | Miro nació como una navaja suiza |
| 38 | contenido | p-titulo-fino | Miro expandió su **product-market-fit** sin un segundo producto |
| 39 | contenido | p-titulo-fino | A **más países** sin construir otro producto |
| 40 | lado-foto | | Plytix: la activación costaba ~3 meses |
| 41 | contenido | p-titulo-fino | Importar el catálogo de Shopify **bajó la activación a minutos** |
| 42 | separador | | 2. El segundo producto |
| 43 | pregunta | p-pregunta | Entonces, ¿cuándo sí construir nuevos productos? |
| 44 | contenido | p-titulo-fino | Tres casos para un **segundo producto** |
| 45 | contenido | p-titulo-fino | Teníamos un **serio problema de Net New MRR** |
| 46 | contenido | p-titulo-fino | Con la generación de contenido, **el precio crecía con el catálogo** |
| 47 | contenido | p-titulo-fino | Generar contenido era un problema distinto… **y justificaba otro producto** |
| 48 | contenido | p-titulo-fino | La oportunidad apareció **hablando con clientes** |
| 49 | contenido | p-titulo-fino | En Landbot, la oportunidad estaba en **lo que ya sabíamos hacer** |
| 50 | contenido | p-titulo-fino | Elegimos el soporte por WhatsApp por tener **más retención** |
| 51 | contenido | p-titulo-fino | En resumen: **cuándo no y cuándo sí** |
| 52 | contenido | p-titulo-fino | Si se vende por el canal que ya tenemos, **hay mucha menos incertidumbre** |
| 53 | caso | | HubSpot |
| 54 | pregunta | p-pregunta | El producto nuevo debe resolver otra necesidad, clara y diferenciada |
| 55 | contenido | p-titulo-fino | Figma y Canva: el producto nuevo **completa un trabajo** |
| 56 | pregunta | p-pregunta | ¿Y si el segundo producto funciona, pero no ayuda al primero? |
| 57 | separador | | 3. Construir el Voltron |
| 58 | contenido | p-titulo-fino | Los productos pueden formar un ecosistema que genera **un valor compuesto** |
| 59 | contenido | p-titulo-fino | Notion empezó con documentos. **Después se expandió** |
| 60 | contenido | p-titulo-fino | Con este sistema buscamos **un crecimiento compuesto** |
| 61 | pregunta | p-pregunta | ¿Pero cómo diseñamos ese producto de productos? |
| 62 | contenido | p-titulo-fino | 1 Empecemos por el final: **la visión y el valor del ecosistema** |
| 63 | contenido | p-titulo-fino | En Landbot: **la visión y el valor del ecosistema** |
| 64 | contenido | p-titulo-fino | 2 Entended **de verdad** a vuestro cliente |
| 65 | contenido | p-titulo-fino | En Landbot: **quién interviene en cada producto** |
| 66 | contenido | p-titulo-fino | 3 Hay que visualizar **el espacio de cada producto** |
| 67 | contenido | p-titulo-fino | Qué papel tiene cada producto en Plytix |
| 68 | contenido | p-titulo-fino | 4 Se puede dibujar **un loop entre productos** |
| 69 | contenido | p-titulo-fino | 5 Los relevos entre productos son **los eslabones críticos** |
| 70 | contenido | p-titulo-fino | Para soldar esos eslabones hay **dos estrategias** |
| 71 | contenido | p-titulo-fino | Pasamos de vender dos productos a **un modelo self-service** |
| 72 | contenido | p-titulo-fino | 6 Se entra por **un caso de uso simple** y se evoluciona |
| 73 | contenido | p-titulo-fino | La escalera de crecimiento de **Miro** |
| 74 | contenido | solo-titulo | Un caso curioso: productos que **se pueden desacoplar a propósito** |
| 75 | caso | | Intercom: Fin |
| 76 | mensaje | | En un sistema multiproducto, **cada producto es más fuerte gracias al sistema** |
| 77 | separador | | 4. Lo verdaderamente difícil |
| 78 | contenido | solo-titulo con-foto | Crear un producto… es **realmente difícil** |
| 79 | contenido | p-titulo-fino | Canibalizar **lo que ya funcionaba** |
| 80 | lado-foto | | Grubhub Pickup |
| 81 | contenido | p-titulo-fino | Construir **«demasiado» a la vez** |
| 82 | contenido | p-titulo-fino | Un producto puede tener PMF y **ser un fracaso para la empresa** |
| 83 | mensaje | | El error en Landbot: un segundo producto desconectado del primero |
| 84 | contenido | p-titulo-fino | A veces hay que **desmontar un producto** |
| 85 | contenido | p-titulo-fino | Con todo esto tenemos **los ingredientes** |
| 86 | contenido | p-titulo-fino | Cinco preguntas **antes de construir vuestro próximo producto** |
| 87 | contenido | final-foto final-largo | Cierre en texto sobre foto con velo |
| 88 | contenido | cierre-sobrio | Gracias |

## Lo que no se copia

La marca manda sobre esta charla en tres detalles: en piezas nuevas **nada se gira** (hay algún sticky y alguna nota inclinados), **no hay DM Mono** (el tema ya lo pasa a DM Sans) y **el rosa claro de fondo** de las cajas de problema se sustituye por gris sutil con el manuscrito rosa.
