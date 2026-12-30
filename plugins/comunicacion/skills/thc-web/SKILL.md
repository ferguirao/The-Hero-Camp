---
name: thc-web
description: Cómo maquetar webs, landings, campañas (Black Friday, lanzamientos), páginas de una sola idea (cuenta atrás, lista de espera, página personal) y emails de The Hero Camp con los componentes de la web. Úsala con thc-estilos cuando haya que diseñar o programar una página o un email.
---

# Webs, landings y emails · The Hero Camp

**Primero carga `thc-estilos` y lee `DESIGN.md` de la marca.** Colores, fuentes, escala, botones, formularios, tarjetas, logo y garabatos salen de ahí (`tokens/tokens.css`, `tokens/componentes-web.css`, `guia/11-elementos-web.md`). Esta skill no tiene valores propios: solo dice cómo se compone una página. Si algo de aquí contradice a la marca, manda la marca.

## Lo que lleva esta skill

| Carpeta | Qué es |
| --- | --- |
| `web/` | Seis páginas de la web real, completas: `inicio`, `curso`, `empresas`, `blog`, `articulo`, `contacto`. Con `web.css` (los estilos de toda la web), `fuentes.css`, `movimiento.js`, fuentes y fotos |
| `web/contenidos.md` | Lo que la web ya cuenta de la escuela, del método, de los programas y de las empresas. Son textos publicados y se pueden usar |
| `catalogo/` | Todos los componentes de la web, uno por archivo, con su código, para qué sirve, qué contenido pide y cómo varía. Índice en `catalogo/README.md`; vista en `catalogo/index.html`; herramienta en `catalogo/catalogo.py` |
| `referencias/` | Capturas de las páginas, landings de fuera (`externas.md`) y errores ya vistos (`no/`) |

**El listón es la web real.** Una ficha de la web tiene de 9 a 12 secciones y casi ninguna repite componente. Una página con cuatro bloques parecidos no está a su nivel aunque esté limpia.

## Tres niveles de reglas

| Nivel | Qué es | Qué entra |
| --- | --- | --- |
| **Siempre** | La marca. No se negocia | Paleta y color por fondo, tipografía, logo de archivo, bordes de 2 px y sombra sólida, garabatos e iconos de la librería, ningún texto girado, ningún dato inventado |
| **Por defecto** | Lo que ya funciona en la web | La secuencia de la página de la que partes, los componentes del catálogo, la forma de la portada |
| **A tu criterio** | Lo que decide cada encargo | Qué secciones hay y en qué orden, qué componente cuenta mejor cada contenido, qué variante, qué componente nuevo hace falta |

## El método

Es el de `thc-estilos` («El método de cualquier pieza»). En una web se concreta así.

### 1. Mira

Abre renderizada la página de `web/` más cercana, entera, y `catalogo/index.html`. Lee `web/contenidos.md` y, en `referencias/externas.md`, las landings del mismo tipo.

| Lo que te piden | Parte de | Qué más mirar en el catálogo |
| --- | --- | --- |
| Landing general, oferta con varios programas | `inicio` | |
| Ficha de un programa, curso o servicio | `curso` | `portada-ponentes`, `pasos-con-foto`, `banda-cifras`, `formadores-carril` |
| Empresas, servicio a medida | `empresas` | `casos-pestanas-cita`, `banda-cifras` |
| Campaña (Black Friday, lanzamiento) | `inicio`, con `portada-oferta` | `franja-aviso`, `cuenta-atras`, `preguntas-dos-columnas` |
| Evento, convocatoria, beca | `curso`, con `portada-ponentes` o `portada-convocatoria` | `barra-datos`, `agenda-bloques`, `foto-y-lista`, `personas-circulo`, `eventos-tarjetas` |
| Cuenta atrás, lista de espera, registro | `curso`, con el email en la portada | `cuenta-atras`, `temario-numerado`, `para-quien`, `pasos-con-foto`. Quien llega quiere saber qué se abre: se le cuenta. Si piden expresamente una sola pantalla, basta la portada |
| Recurso, guía, descarga | catálogo: `portada-recurso` | `temario-numerado`, `autor`, `relacionados` |
| Blog, artículo, contacto | `blog`, `articulo`, `contacto` | |

### 2. Haz el guion

Escribe una tabla con una fila por sección: **qué pregunta de quien visita responde, con qué contenido, qué componente y sobre qué fondo**. Guárdala; se compara al final.

- **Sale de la página de la que partes, completa.** Una sección se quita solo si no tiene sentido para el encargo, no porque el encargo no hable de ella. Si falta contenido, búscalo por este orden: el encargo, `web/contenidos.md`, `thc-entrenadores`. Método, qué incluye, para quién es, certificado, preguntas, empresas y contacto se pueden contar siempre que la página sea de la escuela.
- **Lo que no está en ningún sitio no se inventa:** precio, fecha, plazas, reseñas, casos, cifras. Se quita ese dato, o la sección si vive de él, y se pide al entregar. Nunca se deja un hueco ni un «por confirmar» a la vista.
- **Cada contenido tiene un componente que le va.** Personas: retratos. Orden: pasos o agenda. Comparar: tarjetas o dos columnas. Mucho detalle: acordeón. Cantidad: banda de cifras. Prueba: cita o caso. Lo que se obtiene: la pieza dibujada.
- **La variedad sirve a lo que se cuenta.** Dos secciones seguidas no usan el mismo componente ni la misma composición, y el ancho cambia: centrada, partida, a sangre. Pero un elemento que no responde a nada sobra: una foto cualquiera, una ilustración de adorno, un contador enorme.
- **Ritmo de fondos:** gris sutil o blanco de base; verde oscuro en una a tres secciones, nunca seguidas; una banda lima; verde claro para la respuesta final.

### 3. Escribe

- **El titular dice lo que es** o lo que consigues, con las palabras de quien lo busca. En una ficha puede ser el nombre del programa, con la promesa debajo.
- **Lee solo títulos y botones:** tienen que contar la oferta. «Qué vas a aprender» es mejor que una frase ingeniosa. Sin metáforas ni ejemplos inventados.
- Un texto añade algo a su título. No se dice lo mismo en dos secciones.
- Un solo botón principal, con el mismo texto en toda la página, repetido cada tres o cuatro pantallas.

### 4. Monta

```bash
python3 catalogo/catalogo.py lista                      # qué hay; con una palabra detrás, filtra
python3 catalogo/catalogo.py partir CARPETA curso       # copia una página entera de web/ con todo lo que necesita
python3 catalogo/catalogo.py montar CARPETA cabecera-completa portada-ponentes barra-datos … pie-completo
```

Las dos dejan una carpeta lista: `index.html`, `web.css`, `fuentes.css`, `movimiento.js`, `pagina.css` para lo tuyo, fuentes e imágenes. **Todos los componentes comparten `web.css` y conviven en cualquier orden:** para traer uno a una página basta con pegar su HTML y, si tiene, su `<style>` en `pagina.css`.

- Cambia los textos y las fotos y **conserva clases, tamaños y márgenes**: es lo que hace que se vea acabada. `web.css` no se toca.
- **Cabecera y pie completos** (`cabecera-completa`, `pie-completo`) en cualquier página de la web. Solo en una landing de campaña o de registro la cabecera se queda en logo, enlaces de la página y botón; el pie se mantiene.
- Si mezclas piezas de `inicio` con las de otras páginas, deja `class="mezcla"` en `body`: iguala los márgenes (`montar` ya la pone).
- Al repetir un componente con pestañas, cambia sus `id`.
- **El movimiento es parte de la web:** `movimiento.js` hace que los bloques aparezcan, las cifras cuenten, y funcionen pestañas, carril, filtros y menús. No lo quites.

### 5. Varía o crea

El catálogo es un punto de partida, no una lista cerrada.

1. **Combina:** mete un componente dentro de otro (cifras en un caso, retratos en la pausa oscura, formulario en la tarjeta fija).
2. **Varía:** cambia fondo, columnas, lado, tamaño del protagonista o tipo de contenido. La columna «Cómo varía» da ideas; no son las únicas.
3. **Crea** uno nuevo cuando ninguno cuente bien ese contenido. En una página larga, al menos una sección debería estar pensada para este encargo: es lo que la distingue. Se hace con las piezas de la marca (variables de color, borde de 2 px, sombra sólida, DM Sans, manuscrito) y se mira al lado de los demás: tiene que parecer de la misma web.

**Para añadirlo al catálogo:** `catalogo.py nuevo NOMBRE` crea el archivo con su ficha; se escribe el HTML y su `<style>` con clases propias, `catalogo.py comprobar` revisa las reglas y `catalogo.py indice` lo publica en el índice y en la vista. No hay nada más que tocar. Si la skill está instalada y no se puede escribir en ella (claude.ai), crea el archivo en la carpeta del trabajo (`catalogo.py nuevo NOMBRE CARPETA`), entrégalo con la página y di que se puede añadir al repositorio.

### 6. Compara y corrige

Renderiza a 1280 y a 390, entera (baja hasta el final para que aparezca todo) y la primera pantalla. **Pon al lado la página real de la que partes** y apunta:

- cuántas secciones y cuántos componentes distintos tiene cada una, y qué tiene la real que a la tuya le falte;
- dónde se ve más vacía, más plana o más repetida la tuya;
- qué sobra porque no dice nada.

Corrige y repite. No la entregues si al lado de la real se ve más pobre.

## Reglas que salen de lo que ya ha fallado

- **Portada:** en 1280 × 800 se ven el titular, el botón o el email y el principio de lo siguiente. En el hueco grande va lo que se vende: quién lo da, la clase, el temario, el certificado. Ni una palabra gigante, ni un esquema abstracto, ni un dibujo.
- **El campo de email va arriba,** debajo del titular, cuando la página es para apuntarse.
- **El contador es pequeño** (`cuenta-atras`). Lo grande es qué se abre y cuándo.
- **Ilustraciones de línea** (sol, persona en la caja, ovillo): no se usan como imagen de una página web. No dicen nada de la oferta. Un garabato pequeño que señala o subraya sí.
- **Retratos.** Los de `thc-entrenadores` (`buscar-entrenador.py`) son redondos: van en `personas-circulo`, `portada-ponentes` o en la fila de caras de `portada-centrada`, sobre blanco, gris o verde oscuro, **nunca sobre lima ni verde claro**. `formadores-rejilla` y `formadores-carril` son para fotos rectangulares. Las personas de las fotos de `web/` no se reutilizan.
- **Fotos** de `thc-fotos` (`buscar-foto.py buscar --uso lado-foto`), solo si enseñan lo que dice el texto: una clase, un taller, una pizarra de trabajo. Una taza de café no dice nada. A una cara de banco no se le pone nombre.
- **Logo de la web:** símbolo y «The Hero / Camp» en dos líneas, como en `cabecera-completa`.
- **Letra:** la de los componentes. En los nuevos, titulares en 700, texto de 16 o 18 px, notas de 14, y sus tamaños salen de los que ya hay.
- **Expresión marcada:** una por titular, subrayada en lima o en lima sobre oscuro. Manuscrito encima del titular, en la mayoría de secciones.
- **Nada de** sombras difuminadas, degradados, esquinas redondeadas en cajas, badges de ahorro, cajitas unidas con flechas, grises o verdes parecidos a los de la marca ni textos girados.

## Campañas

- El descuento es la imagen de la portada (`portada-oferta`); a su lado, a qué se aplica, hasta cuándo y el botón. Los programas suben justo debajo, con su precio si lo dan.
- La franja amarilla anuncia la campaña y la fecha de fin; ahí cabe la cuenta atrás.
- Debajo, la página sigue como `inicio`: método, cifras, quién enseña, preguntas y contacto. Quien compra con descuento también quiere saber qué compra.

## Emails

Una columna de 600 px y lo que dice "Emails" en `guia/11-elementos-web.md`: mismos colores, sin sombras ni bordes dibujados con CSS, un único botón lima con texto verde oscuro 700 de 48 px de alto hecho con tabla. Cabecera blanca con el logo, cuerpo blanco con texto negro de 16 px, pie verde oscuro con texto blanco y gris medio. Si no carga DM Sans, cae a Arial.

## Comprobación

Pasa la lista de `DESIGN.md` y además:

- [ ] Al lado de la página real de la que parte, no se ve más pobre: secciones, componentes distintos, composiciones y fotos.
- [ ] Cada sección responde a una pregunta de quien visita y ninguna repite a otra.
- [ ] Dos secciones seguidas no usan el mismo componente.
- [ ] Hay al menos un componente variado o creado para este encargo, si la página es larga.
- [ ] Nada inventado, ningún texto de relleno («Nombre Apellido», «Cliente», «ejemplo.com») y ningún «por confirmar».
- [ ] Cabecera, pie y movimiento funcionan; enlaces de la página, a secciones que existen.
- [ ] Ningún hex en `pagina.css`; `web.css` sin tocar.
- [ ] Mirada entera en escritorio y en móvil.
