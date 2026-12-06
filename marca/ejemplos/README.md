# Ejemplos y referencias visuales

Dos tipos de imagen, para mirar antes de crear cualquier pieza:

- **Láminas (`ejemplos/*.png`)**: hechas con los tokens y archivos de esta carpeta. Enseñan la lógica (qué va con qué). Sus fuentes HTML están en `ejemplos/fuente/`: si cambias un token, vuelve a renderizarlas.
- **Figma (`referencias/*.jpg`)**: páginas del Figma del rebranding. Enseñan el resultado final que buscó el diseñador.

## Qué mirar según lo que vayas a hacer

| Necesito saber… | Mira |
| --- | --- |
| Qué texto, acento, botón, garabato y logo van sobre cada fondo | `ejemplos/combinaciones-por-fondo.png` |
| Cómo se ordenan kicker, callout, titular, sub, texto y nota | `ejemplos/jerarquia-tipografica.png`, `referencias/02-tipografia-escala-por-fondo.jpg` |
| Los errores típicos y su corrección | `ejemplos/si-y-no.png` |
| Cómo se alternan fondos en una serie (deck, carrusel, web) | `ejemplos/secuencia.png`, `referencias/03-color-proporcion.jpg` |
| La paleta con sus valores | `referencias/03-color-marca.jpg`, `referencias/03-color-neutros.jpg` |
| Cómo es una portada | `referencias/07-ejemplo-portada-oscura.jpg`, `07-ejemplo-portada-clara.jpg`, `07-ejemplo-portada-ilustracion.jpg`, `00-portada-rebranding.jpg` |
| Cómo es un separador | `referencias/07-ejemplo-separador-lima.jpg`, `07-ejemplo-separador-rosa.jpg`, `07-ejemplo-separador-foto.jpg` |
| Una pieza de contenido, una cita, una persona | `referencias/07-ejemplo-contenido.jpg`, `07-ejemplo-cita.jpg`, `07-ejemplo-ponente.jpg` |
| Una apertura de capítulo | `referencias/07-ejemplo-apertura-capitulo.jpg` |
| Los garabatos disponibles | `ilustraciones/_hoja-principal.png`, `ilustraciones/_hoja-confeti.png`, `ilustraciones/_hoja-linea.png`, `referencias/04-doodles-hoja.jpg` |
| Cómo se usa cada ilustración de línea (persona en la caja, sol, ovillo, collar, rizo) | `ejemplos/ilustraciones-de-linea.png`, `referencias/08-linea-*.jpg`, `08-contorno-racimo-separador-rosa.jpg` |
| Qué logo, en qué color, con qué zona libre y qué no hacer | `ejemplos/logo.png`, `referencias/07-logo-*.jpg` |
| El estilo de foto | `referencias/05-foto-documental.jpg`, `05-foto-retratos.jpg`, `05-foto-bodegones.jpg`, `05-foto-ejemplos.jpg` |
| Cómo meter una foto en una pieza (velo, al lado, retrato con marco, bodegón, tarjeta, círculo) y qué no hacer | `ejemplos/imagenes-en-composicion.png`, `referencias/07-ejemplo-separador-foto.jpg`, `07-ejemplo-ponente.jpg` |
| Cómo tratar una foto (color, B/N, velo, caja, silueta, círculo) y encuadrarla | `ejemplos/fotografia-tratamiento.png` |
| Qué layout de foto usar en cada formato (slides, web, email, redes) y con qué proporción | `ejemplos/fotografia-layouts.png` |
| Botones, formularios, cabecera, pestañas, tarjetas, acordeón, avisos | `ejemplos/elementos-web.png` |
| Qué icono usar, a qué tamaño y color, y cuándo es un garabato | `ejemplos/iconografia.png`, `iconos/_hoja.png` (el Figma, `referencias/06-iconos-uso.jpg`, enseña Material: toma de él el uso, no la librería) |
| El concepto | `referencias/01-concepto-mismo-adn.jpg`, `01-concepto-bases.jpg`, `01-concepto-posicionamiento.jpg` |

> Ojo con los ejemplos del Figma: algunos usan un lila y un rosa muy claro que no están en la paleta (`guia/decisiones.md`, punto 12). Toma de ellos la composición, no esos colores.

## Regenerar las láminas

```bash
python3 -I ejemplos/fuente/generar.py                  # láminas 1-4
python3 -I ejemplos/fuente/generar_web_e_imagen.py     # imágenes en la composición y elementos web
python3 -I ejemplos/fuente/generar_fotografia.py       # fotografía: tratamiento y layouts por formato
python3 -I ejemplos/fuente/generar_ilustraciones_y_logo.py  # ilustraciones de línea, hoja de línea y logo
python3 -I ejemplos/fuente/generar_iconos.py           # iconografía y hoja de iconos/
node ejemplos/fuente/capturar.js           # los convierte en PNG (necesita Playwright)
```
