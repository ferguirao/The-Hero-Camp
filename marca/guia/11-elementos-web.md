# 11. Elementos web

> Fuente: la web en producción (`the-hero-camp-website`, rama `main`: `public/styles.css`, `interactions.css`, `refinements.css`, `forms-access.css`), pasada a los tokens de la marca. El Figma no define componentes web. Lo que no estaba en la web (interruptor, avisos, migas, estados de error) se añade aquí y está decidido igual que lo demás (`decisiones.md`).

Todos los elementos son del **registro expresivo** (`06-elementos-graficos.md`): borde de 2 px verde oscuro, sombra sólida desplazada y esquinas rectas. El CSS de referencia está en `tokens/componentes-web.css` (clases `thc-*`, necesita `tokens.css`). Lámina: `ejemplos/elementos-web.png`.

## Botones

| Botón | Aspecto | Cuándo |
| --- | --- | --- |
| **Primario** | Lima, texto verde oscuro 700, borde 2 px, sombra `4px 4px 0` verde oscuro, flecha ↗ opcional | La acción principal de la vista: apuntarse, inscribirse, comprar. **Uno por vista** (por pantalla visible o por sección) |
| **Oscuro** | Verde oscuro, texto blanco | Acción secundaria con peso: "Hablemos", "Para empresas". Al lado de un primario o sobre fondos claros donde el lima ya está usado |
| **Secundario** | Blanco con borde y sombra | Acciones de apoyo: descargar temario, ver más |
| **Enlace** | Texto verde oscuro 600 subrayado (2 px, separación 4 px) | Acción terciaria o dentro de un texto |

- Tamaños: **L** 56 px de alto, 16 px de texto (heros y cierres); **M** 48 px, 14 px (todo lo demás); **compacto** 40 px, 14 px y sombra de 3 px, solo dentro de otra pieza (campo con botón, cabecera).
- Texto: verbo + objeto, corto ("Apúntate ya", "Ver programa"). Sin mayúsculas enteras ni Permanent Marker.
- Estados: **hover** fondo verde claro en el secundario o la flecha se desplaza 2 px; **pulsado** se hunde 3 px y pierde la sombra; **foco de teclado** la sombra sólida pasa a rosa (sin contorno exterior); **deshabilitado** gris sutil, texto gris oscuro, borde gris claro y sin sombra.
- Sobre verde oscuro (`.thc-sobre-oscuro` en el contenedor): el primario sigue siendo lima; borde y sombra pasan a blanco; el secundario queda transparente con texto blanco.
- Nunca: botones redondeados, con degradado, con sombra difuminada, ni dos primarios lima juntos.
- Ningún elemento con texto se gira (pegatinas, etiquetas, novedades): todo recto.

## Foco de teclado

Nada lleva contorno exterior. El foco se marca con lo que ya tiene el elemento: la sombra sólida pasa a rosa (botones, tarjetas, casillas, acordeón), el subrayado pasa a rosa (enlaces, navegación, pestañas) y los campos de texto toman la sombra rosa. El lima no sirve para el foco sobre claro: con 1,7:1 no llega al 3:1 que pide WCAG para un indicador de foco. Nunca se quita el foco sin poner otro.

## Formularios

| Elemento | Aspecto |
| --- | --- |
| Etiqueta | Encima del campo, siempre visible, 14 px 600 negro. El placeholder no sustituye a la etiqueta |
| Campo de texto, selector, área | Fondo blanco, borde 2 px verde oscuro, 48 px de alto, 16 px de texto, radio 0 |
| Foco | Sombra sólida rosa `4px 4px 0`, sin contorno (3,9:1 sobre blanco) |
| Ayuda | 13 px gris oscuro, debajo del campo |
| Error | Borde rosa y mensaje debajo en negro con una marca "!" rosa. Di qué falta y cómo arreglarlo ("Faltan cifras: son 9 números"), no "Campo inválido" |
| Deshabilitado | Fondo gris sutil, borde gris claro, texto gris oscuro |
| Casilla y opción | 20 px, borde 2 px; marcada en lima con la marca en verde oscuro. La opción es redonda; la casilla, cuadrada |
| Interruptor | 48 × 28 px; apagado gris sutil, encendido lima. Solo para ajustes que se aplican al momento |
| Campo con botón (newsletter, buscador) | El borde de 2 px es de la fila; dentro, el campo sin borde y un botón primario compacto con su borde y su sombra |

- Un formulario, una columna. Dos columnas solo para pares cortos (nombre y apellidos).
- Pide lo mínimo. La casilla de privacidad, sin marcar por defecto y con enlace a la política.
- El botón de envío es el primario de la vista y dice lo que pasa ("Reservar plaza", no "Enviar").

## Navegación

- **Cabecera**: fondo blanco, 72 px de alto, logo símbolo a la izquierda, enlaces 16 px 500 en verde oscuro y "Contacto" como botón primario compacto (lima) a la derecha. Es el único lima de la cabecera. La página actual lleva subrayado lima de 2 px. Borde inferior de 2 px.
- **Pestañas**: botones unidos con borde de 2 px; la elegida en verde oscuro con texto blanco y una línea lima de 5 px abajo; hover verde claro.
- **Migas**: 14 px gris oscuro; la página actual en verde oscuro 600.
- **Pie**: verde oscuro con texto blanco y enlaces en blanco; el lima solo en el botón de la newsletter.

## Contenido

| Elemento | Aspecto | Cuándo |
| --- | --- | --- |
| **Tarjeta** | Blanca, borde 2 px, sombra `5px 5px 0`. Foto arriba con proporción fija (16:10) y borde inferior; cuerpo con 24 px de margen interior; hover del cuerpo en verde claro | Programas, eventos, artículos. Todas las tarjetas de una rejilla, iguales |
| **Acordeón (FAQ)** | Cajas con borde de 2 px separadas 16 px; pregunta 18 px 600 con "+"; abierta en verde claro con sombra `3px 3px 0` | Preguntas frecuentes, temarios largos |
| **Novedad** | Etiqueta recta con borde de 1 px: "Nuevo" en bloque verde oscuro + texto | Encima del titular del hero para anunciar algo |
| **Chip** | 28 px de alto, 13 px 600; gris sutil (neutro), verde claro (realce) o verde oscuro (categoría) | Modalidad, categoría, filtros |
| **Pegatina** | Amarillo, Permanent Marker en mayúsculas, recta | "Últimas plazas", "Nueva edición". Una por pieza |
| **Aviso** | Caja con borde de 2 px y una barra de 6 px a la izquierda: verde oscuro (información), lima sobre verde claro (hecho), amarillo (atención), rosa (error) | Mensajes del sistema y confirmaciones |

## Movimiento

- Transiciones de 180–200 ms, `ease`. Solo se mueve lo que el usuario toca: botones, tarjetas, pestañas.
- Nada de animaciones de entrada en bucle ni parallax.
- Respeta `prefers-reduced-motion`: sin desplazamientos, solo cambios de color.

## Emails

Mismos colores y botón primario, pero sin sombras ni bordes dibujados con CSS que los clientes de correo no respetan: botón lima con texto verde oscuro 700, 48 px de alto, como tabla. Una columna de 600 px.
