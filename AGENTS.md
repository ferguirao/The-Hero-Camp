# The Hero Camp · guía para agentes

Este repositorio es la **fuente de verdad de la marca de The Hero Camp** y el hub de skills que la aplican. Todo el contenido va en español.

## Qué es fuente de verdad

- **`marca/`** manda sobre cualquier otro material: colores, tipografía, logos, ilustraciones, iconos, fotos y reglas. Si una captura, un PDF antiguo (por ejemplo, el Figma "THC - Website") o el tema de Slidev dicen otra cosa, gana `marca/`.
- Punto de entrada: [`marca/DESIGN.md`](marca/DESIGN.md). Detalle en `marca/guia/`; decisiones cerradas en `marca/guia/decisiones.md` (no se vuelven a preguntar).
- Valores para código: `marca/tokens/tokens.css` y `tokens.json`. Componentes web: `marca/tokens/componentes-web.css`.

## Qué se genera (no lo edites a mano)

| Archivo | Se genera desde | Con |
| --- | --- | --- |
| Bloques `>>> marca: … <<< marca` de `plugins/*/skills/*/plantillas/*.html` | `marca/` | `python3 scripts/sincronizar-plantillas.py` |
| `marca/ejemplos/*.png`, `marca/ilustraciones/_hoja-linea.png`, `marca/iconos/_hoja.png` | `marca/ejemplos/fuente/*.html` | scripts de `marca/ejemplos/fuente/` (ver `marca/ejemplos/README.md`) |
| `marca/referencia/THC-Referencia-Marca.pdf` | tokens, logos, ilustraciones y láminas | `python3 -I marca/referencia/fuente/generar.py` |
| `plugins/comunicacion/skills/thc-web/referencias/paginas/*.jpg` | La web (`the-hero-camp-website`) compilada y servida | `python3 -I scripts/capturar-referencias-web.py URL RUTA-A-LA-WEB` |
| `plugins/comunicacion/skills/thc-web/web/` | La web compilada, limpia de contactos, nombres y clientes (este repositorio es público) | `scripts/traer-web/` (ver su README) |
| `plugins/comunicacion/skills/thc-web/catalogo/{README.md,index.html}` | `catalogo/componentes/*.html` | `python3 catalogo.py indice` en esa carpeta |
| `plugins/comunicacion/skills/thc-presentaciones/tema/{fuentes/*,ilustraciones.svg}` y el bloque de tokens de `tema/styles/base.css` | `marca/fuentes/web`, `marca/ilustraciones/`, `marca/tokens/tokens.css` | `python3 scripts/sincronizar-plantillas.py` |
| `plugins/comunicacion/skills/thc-presentaciones/referencia/` | La charla «Cómo y cuándo construir un producto de productos» publicada (artifact de Fer) | A mano: hojas y slides capturadas del build, frontmatter y HTML de cada slide, estilos compilados |
| `dist/*.zip` (no se versiona: se publica en Releases) | `marca/` y `plugins/*/skills/*` | `./empaquetar.sh` (sincroniza las plantillas, mete iconos y garabatos en sprites con `scripts/hacer-sprite.py` y falla si un zip pasa de 200 archivos o tiene rutas con caracteres fuera de `A-Z a-z 0-9 . _ - /`) |

Herramientas: Python 3, `zip`; para láminas y PDF, Node con Playwright y `pypdf`.

## Dónde tocar cada cosa

| Quiero cambiar… | Toca | Después |
| --- | --- | --- |
| Un color, tamaño o espaciado | `marca/tokens/` y la sección de `marca/guia/` (y la tabla de `DESIGN.md` si sale ahí) | Láminas, PDF y `./empaquetar.sh` |
| Una regla de uso | `marca/guia/<tema>.md` y su resumen en `DESIGN.md`; si cierra una duda, `decisiones.md` | `./empaquetar.sh` |
| Un logo, garabato o icono | `marca/logos/`, `marca/ilustraciones/` (+ `indice.json`), `marca/iconos/` (+ `indice.json`) | Láminas si salen en ellas, `./empaquetar.sh` |
| Cómo se aplica la marca a cualquier pieza | `marca/skills/thc-estilos/SKILL.md` | `./empaquetar.sh` |
| Una skill de formato (web, presentaciones) | `plugins/comunicacion/skills/<skill>/` | Los casos de `evals/` de esa skill, antes y después (`evals/README.md`), y `./empaquetar.sh` |
| Cómo se escribe (voz, titulares, lo que no se escribe) | `marca/guia/12-voz-y-escritura.md` y su resumen en `DESIGN.md` | `./empaquetar.sh` |
| Un caso de prueba o la rúbrica | `evals/` | Nada: no va en los `.zip` |
| Un componente web | `plugins/comunicacion/skills/thc-web/catalogo/componentes/` (`catalogo.py nuevo`, `comprobar` e `indice`) | `./empaquetar.sh` |
| Una skill nueva | ver "Añadir una skill" en el [README](README.md) | `./empaquetar.sh` y `marketplace.json` si es un plugin nuevo |

## Reglas

- **Ningún valor de marca fuera de `marca/`.** Las skills de `plugins/` no llevan hex ni tamaños propios: remiten a `thc-estilos` y a `marca/`. Las plantillas HTML los reciben por los bloques sincronizados.
- **`dist/` no se versiona.** Los `.zip` los genera el CI en cada PR (artefacto descargable) y se publican en Releases solos: al llegar a `main` una versión nueva en los `plugin.json`, `release.yml` crea la etiqueta `vX.Y.Z` y la release con los zips (si esa versión ya tiene release, no hace nada; mientras la versión empiece por 0, la release sale marcada como beta). Para publicar, sube la versión en el PR; no se crean etiquetas a mano. Comprueba antes de cerrar lo mismo que el CI: `python3 scripts/sincronizar-plantillas.py --check`, `python3 -I scripts/comprobar-hex.py` y `./empaquetar.sh`.
- **El CI** (`.github/workflows/ci.yml`) falla si las plantillas no están sincronizadas, si una skill lleva hex propios (salvo el sticky, decisión 20), si las versiones de los plugins no coinciden o si un zip pasa de 200 archivos o tiene rutas inválidas.
- **Versión**: si cambia algo que llega a quien usa los plugins, sube la versión en `marca/.claude-plugin/plugin.json` y `plugins/<area>/.claude-plugin/plugin.json` (hoy van a la par).
- **No muevas carpetas** de `marca/` ni de `plugins/`: las rutas las usan `empaquetar.sh`, `sincronizar-plantillas.py`, los generadores, `marketplace.json` y los `SKILL.md`. Si hace falta, propónlo antes.
- **No inventes recursos**: si falta un SVG, una foto o una licencia, márcalo como pendiente en `decisiones.md` o en el README de la carpeta.
- Las slides se hacen con el tema Slidev que vive en `plugins/comunicacion/skills/thc-presentaciones/tema/` (copiado de `ferguirao/Course-Builder` y alineado con `marca/`). La skill no depende de ningún otro repositorio: si el tema cambia en Course-Builder, se trae aquí.

## Límites

- No hagas push a `main` ni merge sin autorización de Fer. Trabaja en una rama y abre un PR.
- Fusionar a `main` un PR que sube la versión publica una release: es decisión de Fer, como cualquier merge.
- Quien tenga las skills subidas en claude.ai debe volver a subir el `.zip` que cambie (se baja de Releases): dilo en el PR.
