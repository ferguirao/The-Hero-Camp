# Banco de fotos de la marca

18 fotos de Pexels, descargadas por Fer el 2026-12-07. Aquí solo se explica cómo se usa y cuánto pesa; la regla de uso está en `guia/09-fotografia.md` ("Banco de la marca").

- `indice.json`: una entrada por foto (escena, estilo, orientación, usos, personas, tono, avisos, enlace y crédito).
- `ORIGEN.md`: autor, enlace y licencia de cada una, y lo que falta por comprobar.
- Tamaño: unas 2 MB en total (1440 px, JPEG calidad 74, sin metadatos). Están dentro de los zips de `thc-estilos` y `thc-web`, que hoy pesan unos 13 y 9 MB.

## Si claude.ai rechaza un zip por tamaño

No he encontrado un límite en MB para las skills de claude.ai en su documentación (el único número que he visto, 10 MB por skill, es de la API de Anthropic y lo cita una página de terceros, no una oficial). El límite que sí conocemos y comprueba `empaquetar.sh` es de 200 archivos por zip. Si una subida falla por tamaño, la salida más sencilla es sacar `fotografia/banco/` de esos zips y publicarla como una skill aparte (`thc-banco-fotos`) que `thc-estilos` cite; hay que cambiar `empaquetar.sh` y `buscar-foto.py`, que busca el banco junto a sí mismo.

## Cómo añadir una foto

1. Redúcela a 1440 px en el lado largo, JPEG, sin metadatos, con nombre en minúsculas por escena (`taza-azul-sobre-mesa.jpg`).
2. Añade su entrada a `indice.json` (mismos campos que las demás) y su línea a `ORIGEN.md`.
3. `./empaquetar.sh` y mira el tamaño de los zips.
