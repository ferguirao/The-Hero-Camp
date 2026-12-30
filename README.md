# The Hero Camp · marca y skills

Fuente de verdad de la marca de The Hero Camp y skills para que Claude cree material con ella (webs, presentaciones, documentos y cualquier otra pieza) sin tener que explicárselo cada vez.

## Por dónde empezar

| Si eres… | Empieza por |
| --- | --- |
| Una persona que va a diseñar algo | [`marca/DESIGN.md`](marca/DESIGN.md) y las láminas de [`marca/ejemplos/`](marca/ejemplos/README.md), o todo junto en [`marca/referencia/THC-Referencia-Marca.pdf`](marca/referencia/THC-Referencia-Marca.pdf) |
| Alguien que quiere usar las skills | [Usarlas en claude.ai](#usarlas-en-claudeai), [en Claude Code](#usarlas-en-claude-code) o [con otros agentes o LLM](#usarlas-con-otros-agentes-o-llm) |
| Un agente o alguien que va a cambiar el repo | [`AGENTS.md`](AGENTS.md): qué es fuente de verdad, qué se genera y dónde tocar cada cosa |

El repo separa dos cosas:

- **`marca/`: el branding.** La guía de estilos completa, los tokens, logos, fuentes, ilustraciones, iconos, fotos, láminas de ejemplo, el PDF de referencia y la skill `thc-estilos` para aplicarla a cualquier pieza. **Manda sobre cualquier otro material.**
- **`plugins/`: las aplicaciones.** Skills de un formato concreto (web, presentaciones) que toman la marca de `marca/`.

| Plugin | Skill | Para qué |
| --- | --- | --- |
| `marca` | `thc-estilos` | Cómo aplicar la guía de estilos a cualquier pieza, sea cual sea el formato. Lleva dentro la carpeta `marca/` completa. |
| `marca` | `thc-fotos` | Banco de 93 fotos (Unsplash, Pexels y Pixabay) con índice por tema y por uso (cabecera, portada, tarjeta, foto a un lado, fondo con velo, separador, pausa, cierre) y un buscador sin red. |
| `marca` | `thc-entrenadores` | Nombre, cargo, empresa y retrato de cada entrenador, con un buscador. Para piezas que presentan a un entrenador concreto. |
| `comunicacion` | `thc-web` | Webs, landings, campañas y emails con la estructura y los componentes de la web real. Incluye un catálogo ampliable de 48 componentes, seis páginas completas de la web y capturas como referencia. |
| `comunicacion` | `thc-presentaciones` | Presentaciones de formación y charlas 16:9 en Slidev, fichas de ejercicio, documentos y otras piezas con la marca. Lleva dentro el tema de Slidev, una plantilla de charla, guías de maquetación y la charla de referencia («producto de productos») con sus 88 slides. |

## Usarlas en claude.ai

1. Descarga los `.zip` de la [última release](../../releases/latest). Instala siempre `thc-estilos`: las demás dependen de ella. Si tenías `thc-marca`, bórrala: se ha retirado y su contenido está en `marca/` (valores) y en `thc-web` (componentes de página).
2. En claude.ai, abre la configuración, ve a la sección de Skills y sube cada `.zip`.
3. Pídele a Claude, por ejemplo: "Haz la landing del curso [nombre]" o "Maqueta esta presentación con la marca de THC".

## Usarlas en Claude Code

```
/plugin marketplace add ferguirao/The-Hero-Camp
/plugin install marca@the-hero-camp
/plugin install comunicacion@the-hero-camp
```

## Usarlas con otros agentes o LLM

Casi todo es Markdown y archivos normales, así que sirve fuera de Claude:

- **Agentes que leen `AGENTS.md`** (Codex, Cursor, Gemini CLI, Copilot y otros) entienden el repo igual que Claude Code al abrirlo.
- **Las skills siguen el formato abierto `SKILL.md` (Agent Skills)**, que leen muchas herramientas. Descomprime cada `.zip` de la release en la carpeta de skills de tu herramienta (mira su documentación) y pon siempre `thc-estilos`: las demás la nombran. Su zip ya lleva dentro la carpeta `marca/`.
- **Lo propio de Claude** es solo la instalación: `.claude-plugin/` (plugins de Claude Code) y la subida de `.zip` en claude.ai. Fuera de ahí no hace falta.
- **Un chat sin skills** (por ejemplo, un proyecto de ChatGPT o Gemini): sube como conocimiento `marca/DESIGN.md`, `marca/tokens/tokens.css` y la lámina de `marca/ejemplos/` que toque, y pide que los siga.
- `thc-presentaciones` lleva dentro el tema de Slidev: para maquetar slides hacen falta Node y `npm install` en la carpeta de la charla.

## Estructura

```
AGENTS.md                         guía para agentes (CLAUDE.md la importa)
.claude-plugin/marketplace.json   lista de plugins del repo
marca/                            branding (y plugin "marca")
  DESIGN.md                       punto de entrada de la guía
  guia/                           la guía por temas y decisiones.md
  tokens/                         tokens.css, tokens.json y componentes-web.css
  logos/ fuentes/ ilustraciones/ iconos/ fotografia/
  ejemplos/                       láminas PNG de uso y su fuente HTML
  referencia/                     PDF de referencia y su generador
  skills/thc-estilos/SKILL.md     skill para aplicar la marca a cualquier pieza
plugins/
  comunicacion/                   un plugin por área
    .claude-plugin/plugin.json
    skills/
      thc-web/                    web/ (páginas completas), catalogo/ (componentes), referencias/
      thc-presentaciones/         tema/ (Slidev), plantilla-charla/, guia/, referencia/
evals/                            casos de prueba y rúbrica para medir lo que generan las skills (no va en los .zip)
dist/                             un .zip por skill, para claude.ai (generado, no se versiona: va a Releases)
empaquetar.sh                     sincroniza las plantillas con marca/ y regenera dist/
scripts/sincronizar-plantillas.py copia tokens, logo y garabatos de marca/ dentro de las plantillas y del tema de Slidev (--check para comprobar)
scripts/traer-web/                actualiza las páginas y los componentes de thc-web desde la web
scripts/comprobar-hex.py        falla si una skill lleva colores hex propios (lo usa el CI)
.github/workflows/               ci.yml (comprobaciones en cada PR) y release.yml (publica los .zip al llegar a main una versión nueva)
```

## Añadir una skill

1. Decide el área. Si encaja en un plugin que ya existe, crea la carpeta en `plugins/<area>/skills/<nombre-skill>/`. Si es un área nueva (por ejemplo `cursos`), crea `plugins/cursos/` con su `.claude-plugin/plugin.json` y añádelo a `.claude-plugin/marketplace.json`.
2. Dentro, un `SKILL.md` con esta cabecera:

   ```
   ---
   name: nombre-skill
   description: Qué hace y cuándo usarla, en una o dos frases. Es lo que Claude lee para decidir si la usa.
   ---
   ```

   Debajo, las instrucciones. Plantillas, imágenes o datos van en la misma carpeta.
3. Nombres en minúsculas y con guiones, empezando por `thc-`.
4. Si usa la marca, di en el `SKILL.md` que use `thc-estilos` y toma colores, fuentes, logos e ilustraciones de `marca/`. No los copies: en el `SKILL.md`, ningún hex ni tamaño propio. Si lleva una plantilla HTML, pon bloques `/* >>> marca:tokens/tokens.css */ … /* <<< marca */` (o `<!-- >>> marca:logos/svg/… --> … <!-- <<< marca -->`) y deja que `scripts/sincronizar-plantillas.py` los rellene.
5. Añade al menos un caso en `evals/casos/` con un encargo real de esa skill (ver [`evals/README.md`](evals/README.md)).
6. Ejecuta `./empaquetar.sh` para regenerar los `.zip`, sube la versión en el `plugin.json` del plugin y abre el PR: el CI lo comprueba y genera los `.zip`. Al fusionar, si la versión es nueva, la release se publica sola con la etiqueta `vX.Y.Z`.

Quien ya tenga las skills en claude.ai tiene que volver a subir el `.zip` de la que haya cambiado.
