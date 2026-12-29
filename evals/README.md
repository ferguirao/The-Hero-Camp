# Evals de las skills

Casos de prueba para saber si un cambio en una skill mejora lo que genera o solo le añade instrucciones. Cada caso es un encargo real con su material; la pieza que sale se juzga renderizada con la rúbrica.

Esta carpeta no viaja en los `.zip` ni en los plugins: es para quien mantiene el repo.

## Qué hay

| Archivo | Qué es |
| --- | --- |
| [`rubrica.md`](rubrica.md) | Cómo se juzga una pieza: comprobaciones objetivas (pasa o no pasa) y criterios de calidad (1 a 4, con descripción de cada nota) |
| [`referencias.md`](referencias.md) | El listón: las piezas que THC da por perfectas (la nueva web y la charla Voltron) y cómo se usan al juzgar |
| [`casos/`](casos/) | Nueve encargos: seis de web y tres de presentaciones. Cada uno dice qué pone a prueba y qué fallo se espera ver si la skill no lo resuelve |
| [`comparar/`](comparar/README.md) | Cómo comparar dos versiones de las skills: medidas automáticas, variedad y votos a ciegas |
| [`propuestas/`](propuestas/) | Cambios en prueba, como parche. No están aplicados en las skills |
| [`resultados/`](resultados/README.md) | El registro de cada pasada: fecha, versión de las skills, modelo y notas |

## Cuándo se pasan

- **Antes y después de cambiar una skill**: los casos de esa skill, con la versión anterior y con la nueva. Si la nota no sube en ningún criterio, el cambio no se queda.
- **Al cambiar algo de `marca/` que afecte a todas** (un token, una regla de `guia/`): un caso de cada skill (`web-landing-curso`, `pres-personal`).
- **Antes de subir de versión**: todos.

## Cómo se pasa un caso

1. **Sesión limpia.** Una conversación nueva, sin memoria ni contexto del repo, con las skills instaladas como las tendrá cualquiera de THC (los `.zip` de la release en claude.ai, o los plugins en Claude Code). Apunta el modelo.
2. **Pega el encargo tal cual** (bloque "Encargo" del caso) y adjunta solo el material que el caso dice que se entrega. No añadas pistas, no corrijas a mitad: lo que se mide es la primera entrega.
3. **Renderiza** la pieza a imagen: web a 1280 px y a 390 px de ancho, página completa; slides a PNG de 1920 × 1080 en hojas de contacto de seis.
4. **Juzga con la rúbrica** mirando las imágenes, no el código. Quien juzga no sabe qué versión de la skill hizo cada pieza: si comparas dos versiones, baraja las carpetas antes.
5. **Registra** la pasada en `resultados/` (plantilla en su README).

Cada caso se pasa con **dos modelos generadores** (hoy, Sonnet y Opus). Si la pieza solo aprueba con el más capaz, la skill está dejando al modelo lo que debería explicar ella.

## Quién juzga

- Las **comprobaciones objetivas** se pueden automatizar (colores, fuentes cargadas, contraste, desbordes): en webs las mide `comparar/medir.js`; en presentaciones se hacen a mano con la lista de la rúbrica.
- Los **criterios de calidad** los puntúa un modelo juez distinto del generador, con las imágenes y las láminas de `marca/ejemplos/` delante, y una persona de THC revisa al menos las piezas que el juez aprueba por la mínima y las que suspende.
- Un juez que solo ve la pieza tiende a aprobar. Dale siempre al lado la pieza del listón que indica el caso (`referencias.md`) y pídele primero los defectos y después la nota.

## Añadir un caso

Un caso nuevo entra cuando una pieza real ha salido mal y ninguno de los que hay lo habría detectado. Copia la estructura de cualquiera de `casos/`: encargo literal, listón, material, qué pone a prueba, criterios propios y fallos esperados. El material de prueba inventado se marca como ficticio dentro del caso.
