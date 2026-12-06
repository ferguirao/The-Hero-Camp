# Iconos

Subconjunto de marca de [Phosphor Icons](https://phosphoricons.com) 2.1 (licencia MIT, `LICENSE-Phosphor.txt`). Guía de uso: `../guia/10-iconografia.md`. Hoja con todos: `_hoja.png`.

- `light/`: peso de marca, de 24 px en adelante.
- `regular/`: los mismos iconos para 16 y 20 px.
- `indice.json`: grupo, nombre THC y nombre Phosphor de cada icono (el nombre Phosphor sirve para Iconify, `ph:<nombre>-light`, y para buscar en la web).

Los SVG usan `fill="currentColor"`: toman el color del texto. Para añadir uno, descárgalo de phosphoricons.com en Light y Regular, guárdalo con nombre en español en las dos carpetas, añádelo a `indice.json` y regenera la hoja (`python3 -I ejemplos/fuente/generar_iconos.py && node ejemplos/fuente/capturar.js`).

Los logos de redes (`linkedin`, `instagram`…) son marcas de sus dueños: solo para enlazar a los perfiles de THC.
