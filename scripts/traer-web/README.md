# Traer la web a la skill

`traer.js` y `limpiar.py` sacan las páginas; `unir-css.py` junta sus estilos en `web.css` (con `extra.css` al final); `extraer.js` saca los componentes que lista `componentes.json`.

**Pendiente:** algunos retoques de la primera extracción (campos de boletín y tres componentes) se hicieron a mano sobre los archivos ya generados. Si se vuelve a extraer, compara con lo que hay antes de sustituirlo.

Actualiza `plugins/comunicacion/skills/thc-web/web/` desde `the-hero-camp-website`.

1. En la web: `npm ci && npm run build` (deja el sitio en `build/`).
2. Aquí:

```bash
D=plugins/comunicacion/skills/thc-web/web
NODE_PATH=$(npm root -g) node scripts/traer-web/traer.js RUTA-A-LA-WEB/build "$D-nueva"
python3 -I scripts/traer-web/limpiar.py "$D-nueva" marca/fuentes/web marca/skills/thc-fotos/fotos
cp "$D/README.md" "$D-nueva/" && rm -r "$D" && mv "$D-nueva" "$D"
```

3. Mira las seis páginas y busca nombres nuevos.

`limpieza.json` lleva las sustituciones generales. Los nombres de personas y clientes van en `limpieza.local.json`, que **no se versiona** porque este repositorio es público: es una lista de parejas `["expresión regular", "texto que la sustituye"]`, y hace falta para poder ejecutar el script.

`limpiar.py` falla si queda algún script, comentario, contacto o enlace externo. Este repositorio es público: no subas nada sin pasar ese control.

Necesita Node con Playwright y Python con Pillow.
