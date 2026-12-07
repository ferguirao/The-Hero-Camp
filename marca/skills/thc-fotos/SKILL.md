---
name: thc-fotos
description: Banco de fotos de The Hero Camp (72 fotos de Pexels con índice por tema y por uso) y cómo elegirlas y colocarlas en webs, presentaciones, emails, posts y documentos. Úsala siempre que una pieza de THC necesite una foto y no haya una propia, con thc-estilos para el diseño.
---

# Fotos de The Hero Camp

72 fotos de Pexels elegidas por THC, a 1440 px y sin metadatos, con un índice que dice de cada una qué se ve, su tema, orientación, tono, si salen personas, para qué usos sirve y qué hay que vigilar. Funciona sin red y sin claves. Las piezas no llevan crédito.

Tratamiento, proporciones y patrones de composición: `thc-estilos` (`guia/09-fotografia.md`). Entrenadores con nombre: `thc-entrenadores`, nunca una foto de aquí.

## Cómo se elige

```
python3 buscar-foto.py temas
python3 buscar-foto.py buscar --uso lado-foto --orientacion vertical --con-avisos
python3 buscar-foto.py buscar --tema ia
python3 buscar-foto.py buscar --texto "pizarra post-it" --sin-personas
python3 buscar-foto.py usar pizarra-7984479 --a img/
```

1. Decide primero **qué uso** pide el hueco (tabla de abajo) y filtra por él.
2. Afina por **tema** o **texto** según lo que dice la slide o la sección. La foto tiene que decir algo de ese contenido; si se puede quitar sin perder nada, sobra.
3. **Abre la imagen** (`fotos/NOMBRE.jpg`) antes de decidir: el índice describe, no sustituye a mirarla.
4. Lee sus **avisos** (`--con-avisos`) y respétalos. Las marcadas `REVISAR` no se usan sin decir por qué.
5. Copia con `usar`: deja la foto en la carpeta de la pieza y repite los avisos.
6. Si ninguna encaja, **sin foto**: cambia la composición y dilo en la entrega. No busques fuera ni generes una.

## Usos

| Uso | Qué es | Cómo se trata |
| --- | --- | --- |
| `hero-web` | Foto de la cabecera de una web o landing, al lado del titular | Color natural, proporción 4:5 o 1:1 en la columna |
| `lado-foto` | Foto a un lado y texto al otro (slide o bloque de web) | Color natural si no lleva nada encima; ocupa del 38 al 50 % |
| `foto-mensaje` | Foto de fondo de toda la slide o banda, con una frase encima | **B/N y velo verde oscuro al 78 %**, texto blanco |
| `separador` | Fondo de un separador de bloque | Como `foto-mensaje`, con el número o la pregunta del bloque |
| `pausa` | Slide o banda de respiro, sin texto o con una palabra | A sangre; color natural si no lleva texto |
| `cierre` | Última slide o última banda (visión, propósito) | Como `foto-mensaje` |
| `fondo-textura` | Textura clara o detalle (papel, sombras, notas) | Detrás de texto con velo claro o como banda fina |

## Qué uso pide cada pieza

**Web y landing** (`thc-web`). `plantillas/pagina.html` trae dos bloques con foto:
- **Foto a un lado** (`.lado-foto`, y `.foto-izq` para invertirla): uso `lado-foto`. Para explicar para quién es un programa, qué se hace en una sesión o cómo se trabaja.
- **Banda con foto de fondo** (`.banda-foto`): uso `foto-mensaje`, en B/N con velo. Una frase y, como mucho, un botón. Una por página.
- Hero con foto: `hero-web`. Tarjetas de programa o de blog: `lado-foto` horizontal, recortada a 16:10.

**Presentaciones** (`thc-presentaciones`, layouts del tema):
- `lado-foto` → layout `lado-foto`, foto al 38–42 %.
- `foto-mensaje`, `separador`, `cierre` → layout `foto-mensaje` con velo (el layout `separador` no lleva foto: un separador con foto se hace con `foto-mensaje`).
- `pausa` → layout `pausa`.
- Ejemplos en `plantilla-charla/secciones/1-bloque.md` y `plantillas/presentacion.html`.
- Una foto protagonista por slide; en todo el deck, un solo tratamiento para las de fondo.

**Email**: `lado-foto` horizontal a todo el ancho (600 px), sin texto encima.

**Posts de redes (4:5, 1:1)**: `foto-mensaje` vertical con velo para la portada; `lado-foto` en láminas interiores.

**Documentos (A4)**: `lado-foto` o `fondo-textura` en la portada; dentro, solo si ilustra algo concreto.

## Qué hay en el banco

`python3 buscar-foto.py temas` da la lista. A grandes rasgos:

- **Trabajo de producto**: post-its, pizarra, tablero, planificación, diseño, cuaderno, portátil, sala.
- **Personas trabajando**: equipo, mentoría, remoto. Pueden mostrar caras; no se les pone nombre ni se presentan como un entrenador, alumno o cliente concretos.
- **IA y agentes**: abstractos y robots. Muchos tienen azules fuera de la paleta: en B/N o con velo (lo dice su aviso).
- **Metáforas** (camino, bosque, montaña, estrellas, faro, brújula, sombras): solo en separadores, pausas, cierres o cabecera, nunca como foto principal de un contenido.

## Reglas

- Sin crédito en la pieza.
- Una persona de banco nunca lleva nombre ni hace de entrenador, alumno, ponente o cliente concretos.
- Nada de texto encima sin velo. El único velo es verde oscuro y el único filtro, el B/N.
- En una serie (deck, web, carrusel), el mismo tratamiento para todas y fotos de temperatura parecida.
- Las fotos se recortan, nunca se estiran ni se espejan si llevan texto o personas.

## Qué hay en la carpeta

- `indice.json`: una entrada por foto con `nombre`, `archivo`, `tema`, `estilo`, `escena`, `tags`, `para` (uso que sugirió quien la eligió), `orientacion`, `ancho`, `alto`, `usos`, `personas`, `tono`, `avisos`, `revisar` (si toca), `fuente` y `enlace`.
- `fotos/`: las fotos.
- `buscar-foto.py`: búsqueda y copia.

Para añadir fotos: 1440 px en el lado largo, JPEG sin metadatos, nombre `tema-idpexels.jpg` y su entrada en `indice.json`. El zip no puede pasar de 200 archivos.
