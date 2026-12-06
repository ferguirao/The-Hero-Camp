# Ejemplos y referencia visual

Mira estas láminas antes de crear cualquier pieza. Están hechas con los tokens y archivos de esta carpeta, así que enseñan el diseño vigente: la fuente de verdad es este repositorio.

- **Láminas (`ejemplos/*.png`)**: qué va con qué. Sus fuentes HTML están en `ejemplos/fuente/` (solo en el repositorio, no en el `.zip`): si cambias un token, vuelve a renderizarlas.
- **PDF de referencia (`referencia/THC-Referencia-Marca.pdf`)**: todas las láminas juntas, con portada, paleta, contrastes, familias y escala tipográfica. Se regenera con `referencia/fuente/generar.py`.

## Qué mirar según lo que vayas a hacer

| Necesito saber… | Mira |
| --- | --- |
| Qué texto, acento, botón, garabato y logo van sobre cada fondo | `ejemplos/combinaciones-por-fondo.png` |
| Cómo se ordenan kicker, callout, titular, sub, texto y nota | `ejemplos/jerarquia-tipografica.png` |
| Los errores típicos y su corrección | `ejemplos/si-y-no.png` |
| Cómo se alternan fondos en una serie (deck, carrusel, web) | `ejemplos/secuencia.png` |
| La paleta con sus valores | `referencia/THC-Referencia-Marca.pdf` (págs. 5-6: paleta y contrastes), `guia/02-color.md` |
| Cómo es una portada | `ejemplos/secuencia.png` (portada oscura), `ejemplos/ilustraciones-de-linea.png` (portadas claras), portada de `referencia/THC-Referencia-Marca.pdf` |
| Cómo es un separador | `ejemplos/secuencia.png`, `ejemplos/ilustraciones-de-linea.png`, separadores de `referencia/THC-Referencia-Marca.pdf` |
| Una pieza de contenido, una cita, una persona | `ejemplos/secuencia.png`, `ejemplos/imagenes-en-composicion.png` (persona) |
| Una apertura de capítulo | `ejemplos/secuencia.png`, `guia/05-formatos-y-layouts.md` |
| Los garabatos disponibles | `ilustraciones/_hoja-principal.png`, `ilustraciones/_hoja-confeti.png`, `ilustraciones/_hoja-linea.png` |
| Cómo se usa cada ilustración de línea (persona en la caja, sol, ovillo, collar, rizo) | `ejemplos/ilustraciones-de-linea.png` |
| Qué logo, en qué color, con qué zona libre y qué no hacer | `ejemplos/logo.png` |
| El estilo de foto | `ejemplos/fotografia-tratamiento.png`, `guia/09-fotografia.md` |
| Cómo meter una foto en una pieza (velo, al lado, retrato con marco, bodegón, tarjeta, círculo) y qué no hacer | `ejemplos/imagenes-en-composicion.png` |
| Cómo tratar una foto (color, B/N, velo, caja, silueta, círculo) y encuadrarla | `ejemplos/fotografia-tratamiento.png` |
| Qué layout de foto usar en cada formato (slides, web, email, redes) y con qué proporción | `ejemplos/fotografia-layouts.png` |
| Botones, formularios, cabecera, pestañas, tarjetas, acordeón, avisos | `ejemplos/elementos-web.png` |
| Qué icono usar, a qué tamaño y color, y cuándo es un garabato | `ejemplos/iconografia.png`, `iconos/_hoja.png` |
| El concepto | `guia/01-concepto.md`, pág. 3 de `referencia/THC-Referencia-Marca.pdf` |


## Regenerar las láminas

```bash
python3 -I ejemplos/fuente/generar.py                  # láminas 1-4
python3 -I ejemplos/fuente/generar_web_e_imagen.py     # imágenes en la composición y elementos web
python3 -I ejemplos/fuente/generar_fotografia.py       # fotografía: tratamiento y layouts por formato
python3 -I ejemplos/fuente/generar_ilustraciones_y_logo.py  # ilustraciones de línea, hoja de línea y logo
python3 -I ejemplos/fuente/generar_iconos.py           # iconografía y hoja de iconos/
node ejemplos/fuente/capturar.js           # los convierte en PNG (necesita Playwright)
python3 -I referencia/fuente/generar.py     # rehace el PDF de referencia (necesita Playwright y pypdf)
```
