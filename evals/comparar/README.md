# Comparar dos versiones de las skills

Responde a una pregunta: **¿este cambio en las skills da mejores piezas, o solo distintas?** Se generan los mismos encargos con la versión actual y con la nueva, y se comparan de tres maneras que no dependen de quién propuso el cambio.

| Qué se mide | Cómo | Quién |
| --- | --- | --- |
| **Marca** | Paleta, fuentes, contraste, textos girados, desbordes en móvil, imágenes rotas o que no son de la librería, sombras difuminadas | `medir.js`, automático |
| **Uso de lo que tenemos** | Qué logos, fotos del banco, entrenadores, iconos e ilustraciones salen en la página y cuáles de los que tocaban en ese caso faltan (`recursos.json`) | `medir.js`, automático |
| **Variedad** | Cuánto se parece la composición de las páginas de una misma versión entre sí, de 0 a 100 | `parecido.py`, automático |
| **Calidad y creatividad** | Parejas a ciegas del mismo encargo: marca, idea, recuerdo, claridad, recursos, acabado y cuál publicarías | Jueces con `juez.md`, con los lados cambiados, y una persona de THC |
| **Nivel** | Cada página por separado: si se publicaría, qué falla y si ninguna de la pareja es buena | Una persona de THC con `votar.html`; jueces con `juez-nivel.md` como orientación |

## Cuándo se acepta un cambio

Se decide antes de mirar los resultados. Un cambio entra si cumple todo:

1. **No rompe la marca:** no suben los fallos automáticos ni los recursos que faltan.
2. **Aporta:** gana al menos dos de cada tres votos en `idea` y en `elegida`, y baja el parecido entre páginas.
3. **No paga la idea con la marca:** en `marca`, `claridad` y `acabado` no pierde más de la mitad de los votos.
4. **Lo confirma una persona:** su voto a ciegas coincide con el del jurado en al menos dos de las tres parejas.
5. **Es buena, no solo mejor:** esa persona publicaría, tal cual o con cambios, las tres páginas nuevas, y en ninguna pareja marca «ninguna es buena».

Lo que esa persona escribe en «qué falla» decide la siguiente versión: cada defecto que se repite en dos de las tres páginas se convierte en una regla o en un ejemplo de la propuesta.

Si falla el punto 3, el cambio se corrige y se repite. No se acepta a medias.

## Cuánto dura

La ronda es corta: **tres parejas, una por encargo, y una de ellas es una presentación**. Con tres ya se repiten los fallos, que es lo que hace falta para corregir. Se corrige y se vuelve a votar, en vez de alargar la ronda. Si hace falta más muestra (otro modelo, más repeticiones), la miran los jueces de IA, no la persona.

## Cómo se pasa

1. Dos copias de `marca/` y `plugins/` en carpetas con nombres neutros: una tal cual y otra con el cambio (`git apply evals/propuestas/<cambio>.patch`).
2. Una sesión limpia por página, con el encargo del caso pegado tal cual y sin decir que es una prueba. Tres casos distintos y una página por versión, repartiendo los modelos entre los casos. Se amplía solo si los jueces no se ponen de acuerdo.
3. Medir: `NODE_PATH=$(npm root -g) node evals/comparar/medir.js medidas.json capturas 01=web-cuenta-atras=ruta/index.html …`
4. Variedad: `python3 -I evals/comparar/parecido.py medidas.json actual=01,02,03 nueva=04,05,06`
5. A ciegas: `python3 -I evals/comparar/preparar.py capturas ciego caso=01,04 …`. Cada juez recibe `juez.md` y una sola carpeta `orden-N`, nunca la clave.
6. Sumar: `python3 -I evals/comparar/resumen.py ciego-clave.json orden-1=votos-a.json orden-2=votos-b.json`
7. Nivel: `votar.html` es la página de votación. Cambia `P` (encargo de cada pareja), `K` (lado de la versión nueva) y `CL` (nombre de la ronda), y pon las capturas en `img/` como `1X-escritorio.jpg` y `1X-movil.jpg`. Guarda votos y comentarios si se abre como artifact con `db` y `user`; si no, se copian con un botón. La clave no se sube al repositorio hasta que se ha votado.
8. Apuntarlo en `../resultados/`.

Las piezas se generan solo con el encargo y la skill: no se les pasan referencias ni se retocan, porque entonces no se mide la skill. Antes de pedir el voto, quien monta la ronda las mira a tamaño completo; si alguna es floja, corrige la skill y repite, y lo apunta.

Casos recomendados: `web-programa-con-entrenadores` (obliga a usar casi todo el material), `web-campana-con-banco` (fotos) y `web-cuenta-atras` (una sola idea).

## Límites

- El parecido mide la estructura, no el gusto: dos páginas pueden ser distintas y malas.
- El contraste no se mide sobre fotos ni sobre capas superpuestas: ahí decide quien juzga.
- Una imagen fuera de la librería puede ser legítima (el logo de un cliente): se mira a mano.
- `medir.js` solo mide webs. Las presentaciones se votan igual, con las slides apiladas en una imagen, y se revisan con `rubrica.md`.
