# Propuesta: catálogo de componentes

Sin aplicar. Sustituye a «la web real», que ganó la quinta ronda y aun así salía mucho más pobre que la web.

- `catalogo/`: 48 componentes, uno por archivo, con su código, para qué sirve, qué contenido pide y cómo varía. Se ven todos en `catalogo/index.html`. La mayoría sale de la web; los propios llevan `origen: propio`.
- `web/`: las seis páginas completas, con un solo `web.css`, `movimiento.js` (menús, pestañas, carruseles, contadores) y `contenidos.md`, los textos publicados que se pueden reutilizar.
- `skill.patch`: el método nuevo de `thc-web`, y cambios en `thc-estilos` y en la guía del logo.
- `traer-web/`: los scripts que sacan las páginas y los componentes de la web y comprueban que están limpios.

## Añadir un componente

```bash
python3 catalogo.py nuevo mi-componente   # crea el archivo con sus campos
python3 catalogo.py comprobar             # avisa de lo que falta o se sale de la marca
python3 catalogo.py indice                # rehace README.md e index.html
```

No es una lista cerrada: la skill puede combinar, variar o crear componentes para un encargo, y los que valgan se quedan en el catálogo.

## Para aplicarla

Copiar `web/` y `catalogo/` a `thc-web/`, aplicar `skill.patch`, llevar `traer-web/` a `scripts/`, quitar `thc-web/plantillas/` y `referencias/secciones/`, partir las capturas largas de `referencias/paginas/`, actualizar las tablas de `AGENTS.md` y `README.md` que citan esas carpetas, y subir la versión.
