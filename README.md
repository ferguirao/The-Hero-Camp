# The Hero Camp · skills de Claude

Skills para que Claude trabaje con el estilo, los formatos y el contenido de The Hero Camp sin tener que explicárselo cada vez.

El repo separa dos cosas:

- **`marca/`: el branding.** La guía de estilos completa (empieza por [`marca/DESIGN.md`](marca/DESIGN.md)), los tokens, logos, fuentes, ilustraciones, el PDF de referencia (`marca/referencia/THC-Referencia-Marca.pdf`) y la skill `thc-estilos` para aplicarla a cualquier pieza. **Este repositorio es la fuente de verdad** de colores, fuentes y recursos.
- **`plugins/`: las aplicaciones.** Skills de un formato concreto (web, presentaciones, carruseles) que toman la marca de `marca/`.

| Plugin | Skill | Para qué |
| --- | --- | --- |
| `marca` | `thc-estilos` | Cómo aplicar la guía de estilos a cualquier pieza, sea cual sea el formato. Lleva dentro la carpeta `marca/` completa. |
| `comunicacion` | `thc-carrusel-caso` | Carrusel de LinkedIn/Instagram y texto del post contando una formación in-company. Incluye plantilla HTML. |
| `comunicacion` | `thc-web` | Webs, landings, campañas y emails con la estructura y los componentes de la web real. Incluye una página de ejemplo con todos los componentes. |
| `comunicacion` | `thc-presentaciones` | Presentaciones de formación 16:9, fichas de ejercicio, documentos y otras piezas con la marca. Incluye plantilla HTML. |

## Usarlas en claude.ai

1. Descarga los `.zip` de la carpeta [`dist/`](dist). Instala siempre `thc-estilos`: las demás dependen de ella. Si tenías `thc-marca`, bórrala: se ha retirado y su contenido está en `marca/` (valores) y en `thc-web` (componentes de página).
2. En claude.ai, abre la configuración, ve a la sección de Skills y sube cada `.zip`.
3. Pídele a Claude, por ejemplo: "Haz el carrusel de la formación que hicimos en [empresa]" o "Maqueta esta presentación con la marca de THC".

## Usarlas en Claude Code

```
/plugin marketplace add ferguirao/The-Hero-Camp
/plugin install marca@the-hero-camp
/plugin install comunicacion@the-hero-camp
```

## Estructura

```
.claude-plugin/marketplace.json   lista de plugins del repo
marca/                            branding: guía, tokens, logos, fuentes, ilustraciones (y plugin "marca")
  DESIGN.md                       punto de entrada de la guía
  skills/thc-estilos/SKILL.md
plugins/
  comunicacion/                   un plugin por área
    .claude-plugin/plugin.json
    skills/
      thc-carrusel-caso/SKILL.md  una carpeta por skill (plantillas/ con su HTML de ejemplo)
      thc-web/SKILL.md
      thc-presentaciones/SKILL.md
dist/                             un .zip por skill, para claude.ai
empaquetar.sh                     sincroniza las plantillas con marca/ y regenera dist/
scripts/sincronizar-plantillas.py copia tokens, logo y garabatos de marca/ dentro de las plantillas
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
5. Ejecuta `./empaquetar.sh` para regenerar los `.zip` y haz commit.

Quien ya tenga las skills en claude.ai tiene que volver a subir el `.zip` de la que haya cambiado.
