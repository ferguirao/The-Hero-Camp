---
name: thc-carrusel-caso
description: Crea un carrusel de LinkedIn/Instagram (y el texto del post) contando una sesión de formación in-company de The Hero Camp en una empresa. Úsala cuando pidan un carrusel, post o caso sobre una formación hecha en un cliente.
---

# Carrusel de caso in-company · The Hero Camp

Un carrusel por sesión de formación in-company.

**Antes de diseñar, carga `thc-estilos` y lee `DESIGN.md` de la marca.** Colores por fondo, fuentes, logo, garabatos y fotos salen de ahí; esta skill no tiene valores propios. El carrusel es una pieza de redes: registro expresivo de la marca a escala ×2,25 (bordes de 4 px, sombras sólidas de 10 px, esquinas rectas). Si algo de aquí contradice a la marca, manda la marca.

Cada carrusel tiene que conseguir dos cosas:

- Que se vea que la sesión fue útil de verdad: qué problema tenía el equipo y qué se llevaron.
- Que alguien con un problema parecido piense "esto lo necesito en mi empresa" y escriba.

Si es correcto pero no provoca eso, no sirve.

## 1. Material: dónde buscar y qué pedir

El formador te dirá la empresa y el tema. El contenido lo buscas tú, en este orden:

1. La presentación de la sesión (Miro, Google Slides, PDF). Es la fuente principal. Léela entera, no solo los títulos: el carrusel tiene que resumir lo que se contó, con sus frases y sus ejemplos.
2. Los ejercicios reales: pizarras, post-its, plantillas rellenas por los equipos. Son la mejor materia prima visual.
3. Las notas del proyecto con el cliente (Notion u otras) y las transcripciones de la sesión, si las hay.

Antes de diseñar, pide lo que falte:

- Logo del cliente, en blanco o en SVG, para ponerlo sobre verde oscuro.
- 3 o 4 fotos variadas: la sesión, el equipo, la oficina o el edificio. Que no tengan el mismo encuadre. Si vienen en HEIC, conviértelas.
- El enlace a la presentación, si no lo tienes.

## 2. Contenido

Primero, entiende el hilo de la sesión en cinco o seis ideas encadenadas (por ejemplo: "la retención es el asesino silencioso → casi siempre es una activación superficial → en B2B la activación depende de varios roles → la activación es un puente de tres pasos → si se olvidan de volver, diseña un loop"). El carrusel cuenta ese hilo, un eslabón por slide.

Reglas:

- No te inventes resultados, cifras, frases de asistentes ni anécdotas. Si no están en el material, no existen.
- Las frases del formador en la presentación valen oro: úsalas como titulares.
- Si aportas algo que no sale del material (una frase, una metáfora, un dato), dilo en la lista de revisión.
- Confidencialidad: los datos internos del cliente (métricas, problemas de negocio, ideas de sus ejercicios) no se publican sin su ok. Si los usas, márcalos en la lista de revisión.

## 3. Estructura

Entre 6 y 8 slides, vertical 4:5 (1080 × 1350 px), con 88 px de margen. Fondos alternos (blanco, verde oscuro, verde claro), nunca dos oscuros seguidos salvo portada y CTA en los extremos. El rosa, una sola vez (el reto).

| Slide | Para qué | Visual |
| --- | --- | --- |
| Portada | Que se vea con quién fue y que hubo gente | Fondo verde oscuro. Logo del cliente × logo blanco de THC arriba. Manuscrito lima "SESIÓN DE FORMACIÓN IN-COMPANY:" y el tema en blanco. Fotos rectas clavadas en un tablón con cinta amarilla. |
| El reto | Que alguien se reconozca | Fondo rosa, titular y manuscrito en blanco. Algo del propio cliente dibujado: sus productos como bloques con icono y nombre, sus equipos, su flujo. |
| Ideas clave (1 a 3 slides) | Lo que se contó | Cada idea, con una metáfora dibujada (un puente entre marketing y producto) o un esquema hecho a mano (roles que dependen unos de otros, un loop circular). |
| El ejercicio | Que se vea que fue práctico | Un artefacto real del taller redibujado: la pizarra de un grupo con sus post-its. |
| Con qué se fueron | Cerrar el caso | Foto de la sesión a sangre arriba, en B/N; debajo, sobre verde oscuro, titular y una frase concreta de lo que hicieron. |
| CTA | Que escriban | Siempre igual (abajo). |

**CTA fijo.** Fondo verde oscuro. Logo apilado lima grande, recto y cortado por la esquina superior derecha. Manuscrito amarillo "FORMACIÓN IN-COMPANY PARA EQUIPOS DE PRODUCTO". Una pregunta que conecte con el reto del caso, con una palabra en lima. Debajo: "Lo trabajamos con tu equipo, sobre tu producto.", un botón lima rectangular con borde y sombra blancos "Habla con nosotros ↗" y `theherocamp.com/empresas`.

## 4. Cómo son los slides

Cada slide es un titular y un visual potente. Sin visual, el slide no está terminado.

Visuales que funcionan:

- una metáfora dibujada;
- un artefacto real del taller (pizarra, post-its, ficha);
- una foto de la sesión a sangre o en tablón;
- en las slides que cuentan una idea y no la sesión, una foto de banco de ambiente o concepto (del banco de la marca, con `buscar-foto.py banco` y `usar` de `thc-estilos`, sin red ni clave; solo si ninguna encaja, Pexels o Pixabay con `PEXELS_API_KEY` o `PIXABAY_KEY`), copiada a los assets del carrusel, con el tratamiento de `guia/09-fotografia.md` y el crédito `Foto de NOMBRE en Pexels` al final del texto del post. **Nunca** como foto de la sesión, del equipo o del cliente: el carrusel cuenta un caso real y esas fotos son las que traen ellos. Si faltan, se piden; no se rellenan con banco;
- elementos del propio cliente.

No valen: un slide solo de texto, una captura de la presentación tal cual, iconos genéricos como único visual.

Texto:

- Titular de 12 palabras como mucho, DM Sans 600, 88–96 px, verde oscuro sobre claro y blanco sobre verde oscuro o rosa. Una expresión destacada: subrayado lima sobre claro, en lima sobre oscuro.
- Como mucho una frase de apoyo, 36 px, en negro sobre claro y blanco sobre oscuro (nunca gris).
- Manuscrito (Permanent Marker, MAYÚSCULAS, 40 px) una vez por slide para la frase de arriba, y en los post-its del taller.
- Nada por debajo de 28 px.
- Ningún texto girado (ni post-its, ni pegatinas, ni el logo): solo los garabatos pueden girar. Fotos rectas.
- Garabatos de la librería de la marca (`ilustraciones/indice.json`), uno por slide como mucho, nunca dibujados a mano nuevos.
- Prohibido: chips, badges, cajitas con mini textos, iconos decorativos, listas de cinco puntos, degradados, sombras difuminadas, esquinas redondeadas.

`plantillas/carrusel.html` tiene un carrusel completo de ejemplo con cada tipo de slide maquetado solo con los tokens de la marca (lleva dentro una copia de `tokens.css` y del logo; no la edites, se regenera con `scripts/sincronizar-plantillas.py`). Úsalo como punto de partida y cambia contenido, no estructura visual.

## 5. Texto del post

En primera persona, como lo diría el formador: directo, normal, con alguna frase corta suelta y algo de humor si sale solo.

- Empieza por algo concreto de la sesión o del reto del equipo.
- Cuenta el caso como en un café: qué les pasaba, qué hicimos, qué me llamó la atención.
- Entre 80 y 180 palabras. Párrafos de una o dos frases. Sin títulos ni negritas.
- Puede haber imperfecciones de estilo (una frase que empieza por "Y", un paréntesis). Nunca en el contenido.
- Cierra con una invitación de una frase. Cero o un emoji. Sin hashtags salvo que los pidan.

## 6. Cero AI slop

Vale para el post y los slides. Si una frase podría estar en el post de cualquier otra consultora, se reescribe.

Las palabras y estructuras que no se escriben están en `guia/12-voz-y-escritura.md` de la marca ("Lo que no se escribe"): léela antes de redactar y pásale su comprobación al terminar. Antes de entregar, lee el texto como si lo hubiera escrito otro y quita lo que suene a eso.

## 7. Qué entregas

No pidas confirmación del caso antes de empezar: hazlo entero y marca los supuestos.

1. El carrusel diseñado y terminado (lienzo de diseño, HTML o la herramienta que haya), con todos los slides con su visual y su texto final. Solo pueden quedar huecos para material que no te hayan dado, y eso ya lo habrás pedido.
2. El caso en dos líneas: qué le pasaba al equipo y qué se llevaron.
3. El texto del post, listo para pegar.
4. La lista de revisión: lo que has añadido tú y no sale del material, y cualquier dato del cliente que pueda ser confidencial.
