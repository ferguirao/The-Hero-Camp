---
name: thc-fotos
description: Banco de fotos de The Hero Camp (93 fotos de Unsplash, Pexels y Pixabay con índice por tema y por uso) y cómo elegirlas y colocarlas en webs, presentaciones, emails, posts y documentos. Úsala siempre que una pieza de THC necesite una foto y no haya una propia, con thc-estilos para el diseño.
---

# Fotos de The Hero Camp

93 fotos de Unsplash, Pexels y Pixabay elegidas para THC, a 1440 px y sin metadatos, con un índice que dice de cada una qué se ve, su tema, orientación, tono, si salen personas, para qué usos sirve y qué hay que vigilar. Funciona sin red y sin claves. Las piezas no llevan crédito.

Tratamiento, proporciones y patrones de composición: `thc-estilos` (`guia/09-fotografia.md`). Entrenadores con nombre: `thc-entrenadores`, nunca una foto de aquí.

## Cómo se elige

```
python3 buscar-foto.py temas
python3 buscar-foto.py buscar --uso lado-foto --orientacion vertical --con-avisos
python3 buscar-foto.py buscar --tema ia-y-sistemas --destacadas
python3 buscar-foto.py buscar --texto "pizarra post-it" --sin-caras
python3 buscar-foto.py usar pizarra-7984479 --a img/
```

1. Decide primero **qué uso** pide el hueco (tabla de abajo) y filtra por él.
2. Afina por **tema** o **texto** según lo que dice la slide o la sección. La foto tiene que decir algo de ese contenido; si se puede quitar sin perder nada, sobra.
3. **Abre la imagen** (`fotos/NOMBRE.jpg`) antes de decidir: el índice describe, no sustituye a mirarla.
4. **Mejor sin caras.** Prefiere fotos sin rostro: de espaldas, siluetas, manos o sin personas. El buscador las pone primero y marca `[CARAS]` las demás. Una con caras, solo si ninguna sin rostro encaja.
5. Lee sus **avisos** (`--con-avisos`) y respétalos. Las marcadas `REVISAR` no se usan sin decir por qué.
6. Copia con `usar`: deja la foto en la carpeta de la pieza y repite los avisos.
7. Si ninguna encaja, **sin foto**: cambia la composición y dilo en la entrega. No busques fuera ni generes una.

## Usos

| Uso | Qué es | Cómo se trata |
| --- | --- | --- |
| `hero-web` | Foto de la cabecera de una web o landing, al lado del titular o a todo el ancho | Color natural; con texto encima, B/N y velo |
| `portada` | Portada de un deck, un documento o la primera lámina de un carrusel | B/N y velo verde oscuro si lleva el titular encima |
| `tarjeta-web` | Foto de una tarjeta (programa, artículo, evento), recortada a 16:10 | Color natural, sin texto encima |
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

- `producto`: post-its, wireframes, dashboards, móviles con la pantalla en blanco (para poner encima una pantalla propia), tableros.
- `ia-y-sistemas`: código, terminal, placas, prototipos electrónicos, racks.
- `equipos`: equipos ante notas y pizarras, conversaciones, talleres, mentoría. Muchas muestran caras: busca primero las de espaldas o de manos (`--sin-caras`). Nunca se les pone nombre ni se presentan como un entrenador, alumno o cliente concretos.
- `oficio`: cuadernos, manos escribiendo, escritorios, trabajo en remoto.
- `paisaje`: bosques con niebla, carreteras, montañas, mar, dunas, cielos. Solo en separadores, pausas, cierres, portadas o cabecera, nunca como foto principal de un contenido.
- `texturas`: sombras, papel, madera, formas.

Las marcadas `destacada` son las mejores de cada tema: empieza por ellas.

## Reglas

- Sin crédito en la pieza. La autoría y la licencia de cada foto están en el índice.
- Las fotos son para piezas de THC. No se ofrecen sueltas ni como banco a terceros: la licencia de Unsplash no deja montar con ellas un servicio parecido al suyo.
- Se prefieren fotos sin rostro: de espaldas, siluetas, manos o sin personas. Las caras de una pieza de THC son las de su gente (entrenadores, alumnos, clientes, con fotos propias), no las de un banco.
- Una persona de banco nunca lleva nombre ni hace de entrenador, alumno, ponente o cliente concretos.
- Nada de texto encima sin velo. El único velo es verde oscuro y el único filtro, el B/N.
- En una serie (deck, web, carrusel), el mismo tratamiento para todas y fotos de temperatura parecida.
- Las fotos se recortan, nunca se estiran ni se espejan si llevan texto o personas.

## Qué hay en la carpeta

- `indice.json`: una entrada por foto con `nombre`, `archivo`, `tema`, `estilo`, `escena`, `tags`, `para` (para qué la eligieron), `orientacion`, `ancho`, `alto`, `usos`, `personas`, `caras` (si se ven rostros), `tono`, `destacada`, `avisos`, `revisar` (si toca), `fuente`, `autor`, `licencia` y `enlace`.
- `fotos/`: las fotos.
- `buscar-foto.py`: búsqueda y copia.

Para añadir fotos: 1440 px en el lado largo, JPEG sin metadatos, nombre en minúsculas que describa la escena y su entrada en `indice.json`. El zip no puede pasar de 200 archivos.
