---
name: thc-web
description: Cómo maquetar webs, landings, campañas (Black Friday, lanzamientos) y emails de The Hero Camp con la estructura y los componentes de la web. Úsala con thc-estilos cuando haya que diseñar o programar una página o un email.
---

# Webs, landings y emails · The Hero Camp

**Primero carga `thc-estilos` y lee `DESIGN.md` de la marca.** Colores, fuentes, escala, botones, formularios, tarjetas, logo y garabatos salen de ahí (`tokens/tokens.css`, `tokens/componentes-web.css`, `guia/11-elementos-web.md`). Esta skill no tiene valores propios: solo dice cómo se compone una página. Si algo de aquí contradice a la marca, manda la marca.

`plantillas/pagina.html` es una landing completa hecha solo con los tokens y las clases `thc-*` de la marca. **Parte siempre de ella**: lleva dentro una copia de `tokens.css` y `componentes-web.css` (no la edites; se regenera con `scripts/sincronizar-plantillas.py`). Para una página nueva, copia la plantilla, cambia el contenido y, si necesitas maquetación nueva, usa las variables de la marca (`--thc-*`, `--fondo`, `--titular`, `--texto`, `--espacio-*`…), nunca hex sueltos.

## Antes de maquetar: elige una referencia

La plantilla da el código; el listón de calidad lo dan las capturas de la web real en `referencias/` (fichas en `referencias/README.md`).

1. **Elige la página de referencia** más parecida a lo que te piden: `inicio` (marca u oferta con varios productos), `curso` (ficha de un programa, producto o servicio), `empresas` (oferta B2B o a medida), `blog` (portada de contenidos). Para equipo o una persona, evento, recurso o artículo, mira "Otras páginas" en las fichas.
2. **Ábrela entera** (`referencias/paginas/<pagina>-escritorio.jpg`) y los recortes de las secciones que vayas a usar (`referencias/secciones/`). Copia su secuencia de secciones y el recurso visual de cada una; adapta el contenido, no inventes otra composición.
3. **Pide el material** que esa referencia necesita (fotos, retratos, logos, cifras, casos). Lo que falte se resuelve con otro recurso de las fichas (ver "Sin foto"), nunca con un dato inventado.
4. **Al terminar, compara** tu página renderizada con la referencia, en escritorio y en móvil.

## Cada sección, su recurso visual

En la web ninguna sección es solo texto, y dos seguidas no repiten recurso. Los recursos son los de las fichas: muro o rejilla de retratos, tarjetas con foto, pasos numerados, banda de cifras, pestañas con cita, acordeón, chips, logos, vídeo, pieza dibujada (certificado), datos de contacto en cajas. Cada sección abre con manuscrito y un titular con una expresión destacada.

## Sin foto

Que haya foto depende de lo que pida la pieza, no de la plantilla. Si la referencia lleva foto y no hay ninguna, cambia el recurso por otro de las fichas que no la necesite:

- **Hero:** el centrado de `curso` (chips, titular, botones y, si hay, una fila de caras) o el de `blog` (titular centrado con la expresión en caja lima). No dejes el hueco de la columna derecha.
- **Resto de secciones:** pasos numerados, cifras, pestañas con cita, acordeón, chips o tarjetas sin foto.
- **Ilustraciones de línea** (sol, ovillo, collar, persona en la caja) solo donde dice `guia/08-ilustraciones.md`: portadas, separadores y cierres, grandes, sueltas y sangrando o como marca de agua. Nunca dentro de una caja con borde y sombra como si fueran la foto del hero.

## Registro

Web, landings, campañas y emails van en el **registro expresivo** de la marca: bordes de 2 px verde oscuro, sombras sólidas desplazadas, esquinas rectas. Nada de sombras difuminadas, degradados ni efectos.

## Ritmo de una página

El fondo por defecto es **blanco**. Gris sutil para agrupar una sección, verde oscuro para las de peso (oferta, pie), lima solo para la banda de cifras, verde claro para la respuesta (contacto). Nunca dos secciones oscuras seguidas. Entre secciones de distinto fondo, un borde de 2 px.

Orden típico de una landing (el de la plantilla):

1. Franja de aviso (amarilla, opcional)
2. Cabecera (blanca)
3. Hero (blanco) con muro de retratos
4. Logos de empresas (blanco)
5. La oferta: programas o cursos (verde oscuro)
6. Método o cómo funciona, en pasos (gris sutil)
7. Banda de cifras (lima)
8. Profesores o personas (blanco o gris sutil)
9. Empresas o casos (verde oscuro)
10. Preguntas frecuentes (blanco)
11. Contacto (blanco, con caja verde claro)
12. Pie (verde oscuro)

## Componentes de página

Lo que no está aquí (botones, campos, pestañas, acordeón, chips, pegatina, avisos) es el componente de `componentes-web.css` tal cual.

- **Franja de aviso.** Amarilla, texto verde oscuro de 14 px en 600, centrado, una línea con un enlace. Anuncia campaña o convocatoria y su fecha de fin.
- **Cabecera.** `.thc-cabecera`: símbolo del logo a la izquierda, enlaces y **Contacto como botón primario compacto lima** a la derecha (el único lima de la cabecera). Página actual con subrayado lima.
- **Hero.** Dos columnas. Novedad (`.thc-novedad`) arriba; H1 hasta 80 px en 600 con una expresión subrayada en lima y, si hace falta, el sub en el mismo tamaño y color en 400; entradilla en Body L negro; botón primario L lima con flecha y uno secundario; tres pruebas (cifra en 700, texto en Body S gris oscuro) bajo una línea gris claro. A la derecha, el muro de retratos: fotos reales en rejilla de 3 columnas, borde y sombra, nombre y empresa en una franja verde oscuro.
- **Logos de empresas.** Kicker H6 y logos monocromos en gris oscuro.
- **Cabecera de sección.** Dos columnas alineadas abajo: manuscrito (Permanent Marker en mayúsculas, rosa sobre claro, amarillo o lima sobre oscuro, uno por sección) + H2 a la izquierda; entradilla a la derecha.
- **Tarjeta de programa.** `.thc-tarjeta`: foto 16:10, etiqueta de fecha recta en la esquina, como mucho una `.thc-pegatina` recta. H3, una línea de descripción, datos en `.thc-chip`, plazas en Body S 600, y pie con precio (antiguo tachado en gris oscuro encima del nuevo en 700) y "Ver programa" como `.thc-enlace`. Sobre verde oscuro la sombra de la tarjeta va en lima. Rejilla de tres, cuatro como mucho.
- **Pasos del método.** Tarjetas con número en 700 grande y un trazo lima debajo, H3, dos líneas y una foto 4:3 con borde.
- **Banda de cifras.** Fondo lima, bordes de 2 px, cuatro columnas separadas por líneas de 2 px; cifra en 700 con números tabulares y etiqueta en 600, todo en verde oscuro.
- **Profesores.** Retrato 3:4 con borde de 2 px y sombra; nombre en H4 y cargo en gris oscuro.
- **Empresas y casos.** Sección verde oscuro con `.thc-pestanas` a la izquierda y la tarjeta del caso (blanca, borde, sombra lima) con la cita a la derecha.
- **Preguntas frecuentes.** `.thc-acordeon`.
- **Contacto.** Caja verde claro con borde y sombra: manuscrito, H2, entradilla y datos de contacto, con el primario de la vista.
- **Pie.** Verde oscuro, texto blanco, kickers en gris medio. Lema en H2 400 con una expresión en 700. Boletín con `.thc-fila` (campo + botón compacto lima dentro). El lima solo en ese botón.

## Campañas (Black Friday, lanzamientos)

- El descuento va en el titular con el subrayado lima ("Un **35 % menos** en todos los programas"). Nunca en badges de ahorro.
- La franja amarilla anuncia la campaña y la fecha de fin.
- La cuenta atrás, si la hay, va en la banda lima: cifras grandes en 700 separadas por líneas de 2 px, con la etiqueta debajo.
- El regalo o extra va en una caja verde claro con borde y sombra, con una pegatina recta.
- Los packs se explican con una frase o con pasos numerados, nunca con cajitas unidas por flechas.

## Emails

Una columna de 600 px y lo que dice "Emails" en `guia/11-elementos-web.md`: mismos colores, sin sombras ni bordes dibujados con CSS, un único botón lima con texto verde oscuro 700 de 48 px de alto hecho con tabla. Cabecera blanca con el logo, cuerpo blanco con texto negro de 16 px, pie verde oscuro con texto blanco y gris medio. Si no carga DM Sans, cae a Arial.

## Errores que ya han salido (`referencias/no/`)

- Texto oscuro sobre verde oscuro, o lima como color de texto sobre claro.
- Solo el texto "THE HERO CAMP" en lugar del logo.
- Tarjetas con borde fino gris y sin sombra sólida (parecen de cualquier SaaS).
- Badges de ahorro, cajitas encadenadas con flechas, botones redondeados o sin borde.
- Grises o verdes "parecidos" a los de la marca, pesos 900 o tracking muy apretado.
- Pegatinas, etiquetas o manuscritos girados: en THC ningún texto se gira.
- Una ilustración de línea (el sol) dentro de una caja verde claro con borde y sombra, ocupando el hueco de la foto del hero (`landing-ilustracion-en-caja.png`).
- Secciones de solo texto, una detrás de otra, sin el recurso visual de la referencia.

## Comprobación

Pasa la lista de `DESIGN.md` y además:

- [ ] Sigue una página de `referencias/` y se parece a ella al compararlas renderizadas.
- [ ] Cada sección tiene su recurso visual y no repite el de la anterior; ninguna es solo texto.
- [ ] Ninguna ilustración de línea metida en una caja como imagen del hero.
- [ ] Un solo primario lima por vista (más Contacto en la cabecera).
- [ ] Foco visible sin contorno exterior (lo dan los componentes de la marca).
- [ ] Ningún hex fuera de los tokens en el CSS de la página.
- [ ] Mírala renderizada en escritorio y en móvil antes de entregar.
