# 10. Iconografía

> Librería: Phosphor Icons (MIT), peso light, en `iconos/`.
> Láminas: `ejemplos/iconografia.png` (uso) e `iconos/_hoja.png` (subconjunto de marca).

Los iconos aportan la estructura y el rigor que se espera de expertos en producto digital. Como DM Sans, garantizan una ejecución limpia, y son el lienzo sobre el que destacan los garabatos: **los iconos aseguran que el sistema funcione; los garabatos, que la marca emocione.**

## Librería: Phosphor, peso light

- **[Phosphor Icons](https://phosphoricons.com)**: unos 1.500 iconos, cada uno en seis pesos (thin, light, regular, bold, fill, duotone). Geometría redonda y abierta, terminaciones redondeadas: la misma familia visual que DM Sans, outlined y de trazo fino.
- **Licencia MIT**: uso comercial libre, se puede modificar y redistribuir sin atribución visible. Solo hay que conservar el aviso de licencia al redistribuir los archivos (`iconos/LICENSE-Phosphor.txt`).
- **Peso de marca: light.** Regular solo en tamaños pequeños (ver tabla). Nunca thin, bold ni duotone. Fill solo para el estado "activo" de un control (una estrella marcada, una pestaña seleccionada).

### Por qué Phosphor y no otra

| Librería | Iconos | Licencia | Trazo | Encaje con la marca |
| --- | --- | --- | --- | --- |
| **Phosphor** (elegida) | ~1.500 × 6 pesos | MIT | Pesos fijos; light ≈ Material 300 | Redondeada y cálida como DM Sans; tiene pesos, así que light/regular cubren todos los tamaños sin tocar nada. Menos vista que Material o Lucide. |
| Tabler | ~5.500 outline | MIT | Ajustable | La que más iconos tiene, pero más técnica y de panel de control; con trazo fino pierde detalle. Buena reserva si un día falta algo muy concreto. |
| Lucide | ~2.500 | ISC | Ajustable | Muy limpia, pero es la de shadcn y medio internet: el mismo problema que Material. |
| Iconoir | ~1.400 | MIT | Ajustable | Elegante pero más fría y con menos iconos de formación y personas. |

Comparadas con los mismos 12 iconos junto a DM Sans y un garabato (6 dic 2026). Remix (Apache 2.0) y Streamline (la versión gratuita pide atribución) se descartaron por estilo y licencia.

## Cómo conseguir y usar los iconos

- **Subconjunto de marca en `iconos/`**: 80 iconos con nombre en español (`iconos/light/` e `iconos/regular/`, mismo nombre). `iconos/indice.json` da el nombre de Phosphor de cada uno. Usa estos primero; si falta alguno, búscalo en <https://phosphoricons.com> (filtro "Light", descarga SVG) y, si se va a repetir, añádelo a `iconos/` y al índice.
- **Figma**: plugin gratuito "Phosphor Icons" (elige peso Light).
- **HTML sin build**:
  ```html
  <link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.2/src/light/style.css">
  <i class="ph-light ph-calendar-blank" aria-hidden="true"></i>
  ```
  O pega el SVG de `iconos/light/` en línea: usa `fill="currentColor"`, así que toma el color del texto.
  En el `.zip` de la skill `thc-estilos` no hay carpetas `light/` y `regular/`: cada peso es un sprite (`iconos/light.svg`, `iconos/regular.svg`) con un `<symbol id="nombre">` por icono. En web, pega el sprite oculto y usa `<svg width="24" height="24"><use href="#acuerdo"/></svg>`; para el SVG suelto, `python3 extraer-svg.py marca/iconos/light.svg acuerdo`.
- **React**: `npm i @phosphor-icons/react` → `<CalendarBlank weight="light" />`.
- **Astro, Slidev, Vue (Iconify)**: `npm i -D @iconify-json/ph` → nombre `ph:calendar-blank-light` (`<Icon name="ph:calendar-blank-light" />` con astro-icon; `<ph-calendar-blank-light />` en Slidev).
- **Documentos y presentaciones fuera de código** (Google Slides, Keynote, PowerPoint): inserta el SVG de `iconos/light/` y cámbiale el color.

## Tamaño y peso

El icono mide lo que la línea de texto que acompaña (1–1,25 em) y se alinea a su centro óptico, separado del texto por 8 px (`--espacio-2`), o 4 px (`--espacio-1`) si va pegado dentro de un chip o una etiqueta.

| Tamaño | Peso | Trazo resultante | Dónde |
| --- | --- | --- | --- |
| 16 px | regular | 1 px | Texto pequeño, chips, notas |
| 20 px | regular | 1,25 px | Botones, campos de formulario, menús |
| 24 px | light | 1,1 px | Tamaño por defecto: listas, datos de programa, navegación |
| 32 px | light | 1,5 px | Tarjetas, ventajas, slides |
| 48 px | light | 2,25 px | Máximo. Cabecera de una tarjeta grande o de una slide de datos |

Por encima de 48 px deja de ser un icono y pasa a hacer de ilustración: usa un garabato. El trazo debe quedar entre 1 y 2,25 px; por eso por debajo de 24 px se usa regular.

## Color por fondo

El icono toma el color del texto al que acompaña, que en la práctica es el del titular de ese fondo (`02-color.md`):

| Fondo | Icono |
| --- | --- |
| Blanco, gris sutil, verde claro | Verde oscuro (o negro si va pegado a texto negro) |
| Verde oscuro | Blanco. Lima solo si es la acción |
| Lima | Verde oscuro |
| Rosa | Blanco |

- **Lima solo cuando el icono es la acción** (o va dentro de un botón, con el color del texto del botón). Nunca lima sobre fondo claro: no se lee.
- Nunca rosa ni amarillo en iconos: esos colores son de los garabatos y del manuscrito.
- Gris oscuro solo para iconos de apoyo junto a texto de apoyo (una nota, un pie).

## ¿Icono o garabato?

| Necesito… | Es un… |
| --- | --- |
| Que se entienda una función, un dato o un estado (fecha, duración, lugar, descargar, cerrar, error) | **Icono** |
| Que algo emocione, se destaque o tenga personalidad (titular, cita, portada, cierre) | **Garabato** (`08-ilustraciones.md`) |

Pueden convivir en la misma pieza, pero no en el mismo elemento: los datos de un programa llevan iconos y el titular de esa sección, como mucho, un garabato. Nunca un icono hace de garabato (gigante, girado, de color de acento) ni un garabato hace de icono (en un botón o en una lista).

## Cuándo usar iconos

- **Interfaces**: botones, menús, navegación, formularios, estados (error, aviso, éxito).
- **Datos funcionales** donde la legibilidad pesa más que la expresión: fecha, duración, formato, lugar, plazas de un programa; contacto; listas de ventajas o de lo que incluye.
- **Diagramas y esquemas** que necesitan máxima limpieza.
- **Redes sociales**: los logos de `iconos/` (LinkedIn, Instagram…) solo para enlazar al perfil, nunca como decoración. Son marcas de terceros: no se cambian de forma.

## Reglas

**Sí**
- Una sola librería y un solo peso por tamaño en toda la pieza.
- Sueltos, sin caja, al tamaño del texto y en su color.
- Con texto al lado salvo en controles universales (cerrar, menú, buscar, flechas de carrusel); en esos casos, con `aria-label` o texto oculto. Si el icono acompaña a un texto, `aria-hidden="true"`.
- Las flechas de acción (→) en botones y enlaces, siempre `flecha-derecha` y a la derecha del texto.
- Mismo icono para el mismo concepto en toda la serie (calendario = fecha, reloj = duración).

**No**
- Mezclar Phosphor con Material, otras librerías o emojis.
- Círculos o cuadrados de color detrás (salvo un botón de icono, que usa los estilos de botón de `11-elementos-web.md`).
- Iconos de más de 48 px, girados o como decoración: eso es un garabato.
- Rosa, amarillo o lima sobre fondo claro.
- Deformar, cortar, cambiar el grosor a mano o añadir sombras.
- Un icono por cada línea de un texto corrido: solo en listas cortas de datos (3–6).
