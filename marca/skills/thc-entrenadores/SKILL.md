---
name: thc-entrenadores
description: Nombre, cargo, empresa y retrato de los entrenadores (formadores) de The Hero Camp. Úsala cuando una pieza de THC mencione o presente a un entrenador concreto (slide de ponente, ficha de curso, web de un programa, cartel de evento, carrusel), con thc-estilos para el diseño.
---

# Entrenadores de The Hero Camp

El directorio de las personas que dan formación en The Hero Camp: nombre completo, cargo, empresa y retrato. Los entrenadores han dado permiso para usar su nombre y su foto en los materiales de la escuela (decisión 33 de la marca). Todo lo que hay aquí es público: fichas de theherocamp.com y perfiles profesionales.

El diseño (tratamiento de la foto, tipografía, colores) no está aquí: sale de `thc-estilos`.

## Cuándo se usa

- Una slide o un bloque que presenta a quien da la sesión.
- La sección de formadores de una web o landing de un programa.
- Un cartel, post o carrusel de un evento o una formación con ponentes con nombre.

No se usa para ilustrar: un retrato de un entrenador nunca hace de "foto de formador" genérica ni acompaña un texto que no trata de esa persona. Para fotos de ambiente, el banco de fotos de la marca.

## Cómo se usa

```
python3 buscar-entrenador.py buscar "nombre apellido"
python3 buscar-entrenador.py usar ID --a carpeta/de/la/pieza/
```

`buscar` no distingue tildes ni mayúsculas. `usar` copia el retrato y escribe nombre y cargo tal como deben salir. Sin red ni claves.

## Reglas

1. **Nombre y cargo, tal cual del índice.** No los completes ni los traduzcas. Si el encargo da otro cargo, manda el del encargo y dilo en la entrega.
2. **Cargo sin confirmar** (`cargo_confirmado: false`): úsalo, pero avisa en la entrega de que hay que comprobarlo antes de publicar. Si la empresa es "Por confirmar", no la pongas: solo el nombre y el rol.
3. **Sin retrato** (`retrato: null`): deja el hueco marcado y pide la foto. Nunca otra foto en su lugar, ni una generada, ni una silueta que parezca esa persona.
4. **No está en el índice**: no inventes cargo ni busques una foto por tu cuenta. Pregunta.
5. **Tamaño**: cada retrato dice su `resolucion`.
   - `alta` (1000 px o más): retrato grande, por ejemplo media slide o una ficha destacada.
   - `media` (600–999 px): tarjeta web, ficha o foto de apoyo en una slide; no a sangre.
   - `miniatura`: solo avatar pequeño; pide el original si la pieza se publica.
   
   Lee también `avisos_retrato`: hay encuadres abiertos o circulares que no sirven para un primer plano.
6. **Varios entrenadores en una misma pieza**: mismo encuadre, mismo tamaño y mismo tratamiento para todos (las reglas de series de `thc-estilos`).

## Qué hay en la carpeta

- `indice.json`: un registro por entrenador con `id`, `nombre`, `rol`, `empresa`, `cargo_confirmado`, `verificacion` (de dónde sale el dato), `retrato`, `retrato_px`, `resolucion`, `uso_retrato`, `avisos_retrato`, `fuente_retrato` y `fuentes`.
- `fotos/`: los retratos, sin metadatos.
- `buscar-entrenador.py`: búsqueda y copia.
