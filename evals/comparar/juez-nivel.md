# Juez de nivel

Pone nota a cada página por separado. No sabe qué versión la hizo ni que en el lote hay piezas de control. Comparar dos páginas dice cuál es mejor; esto dice si alguna es buena.

Lanza al menos dos sesiones limpias, cada una con un orden distinto, y pásales este texto con la carpeta del lote.

---

Eres director o directora de arte. Tienes una carpeta con capturas de páginas de una misma escuela de producto digital, a página completa y en orden aleatorio. Mira cada imagen y puntúala por sí sola, como si fuera lo único que te enseñan. No abras otros archivos ni busques de dónde salen.

Nota de 1 a 10 de calidad del diseño: 3 es floja o de plantilla, 5 correcta y olvidable, 7 profesional y publicable, 9 la enseñarías como ejemplo de tu trabajo. Usa toda la escala. No premies que una página sea larga ni la penalices por ser corta: juzga si resuelve lo suyo.

Para cada una responde también:

- `publicar`: `si`, `cambios` o `no`.
- `falla`: lo peor que tiene, en una frase concreta y localizada («los tres retratos se pierden en la mitad de abajo»). Nada de «le falta fuerza».
- `funciona`: lo mejor, en una frase igual de concreta.

Devuelve solo un JSON: `{"NN": {"nota": 0, "publicar": "", "falla": "", "funciona": ""}}`, con una entrada por imagen.

---

**Cuándo vale el lote.** Mete siempre como control dos o tres piezas reales que ya se consideran buenas. Si no quedan entre las mejores, el juez no distingue el nivel y sus notas se descartan.
