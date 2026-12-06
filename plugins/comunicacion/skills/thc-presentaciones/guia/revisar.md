# Revisar slides

## Bucle visual

1. Exporta: `npx slidev export <deck> --format png --output <carpeta>`.
2. Monta hojas de contacto de 6 slides (2 columnas, 3 filas) con numeración visible y míralas una a una. Sin poppler ni PIL se puede hacer con Swift y AppKit.
3. Anota por número de slide los problemas y arregla por lotes.
4. Reexporta y comprueba solo las slides tocadas, más las que usen el mismo layout si cambiaste un layout.

## Qué mirar

- **Desborde:** texto cortado abajo, figura que tapa el título, pies encima del contenido.
- **Huecos:** más de un tercio de la slide vacío sin intención; imagen que no carga; slot vacío.
- **Garabatos:** separadores con garabato, ninguno repetido sin motivo ni que contradiga el mensaje, uno por slide, color correcto sobre el fondo (ver `garabatos.md`).
- **Aire:** título separado del contenido, tarjetas separadas de las notas, nada apelotonado ni pegado al borde (ver "Espacios y ritmo vertical" en `maquetacion.md`). Si se ve apretado, sube el espacio o recorta contenido.
- **Saltos de línea:** ningún título parte una expresión por la mitad ni deja una palabra o una pregunta cortada; si pasa, `.linea` o `.nb` (ver `maquetacion.md`).
- **Jerarquía:** una cosa domina la slide; el título afirma algo.
- **Negrita:** ninguna tarjeta, chip, eslabón o título lleva todo su texto en negrita sin texto más ligero cerca. En títulos de contenido, peso 400 con negrita solo en lo clave.
- **Verde claro:** no más de un 20 % de la slide ni en grupos de muchos elementos (usa el gris sutil). Sin texto gris dentro de verde. Los fondos oscuros son `--thc-verde-oscuro`, nunca un negro nuevo.
- **Elementos vacíos:** ninguna caja con solo un título y nada más.
- **Títulos:** en slides de contenido, hasta 1,7 rem; los grandes solo en portada, separador, mensaje o pregunta.
- **Ritmo de formatos:** en cada 8 slides hay una a sangre, un visual dibujado y un grupo de tarjetas con jerarquía; no hay más de 2 seguidas de «título + un bloque» (ver `diseno-elegante.md`).
- **SVG:** el texto de los SVG lleva el tamaño en `style`, no en atributos (si se ve gigante, es eso).
- **Variedad:** no más de 3 slides seguidas del mismo layout; hay pausas visuales.
- **Marca:** colores, tipografías, fuente de acento solo donde toca, logo bien puesto.
- **Datos:** nada inventado; lo que falta es `TODO(autor)` o `UNKNOWN`; las cifras ajenas llevan fuente.
- **Imágenes:** crédito visible, nota de uso interno, memes marcados.
- **Voz:** frases que explican qué pasó o qué muestra el dato; nada de eslóganes ni de muletillas de IA (`guia/12-voz-y-escritura.md` de la marca; `stop-slop` si está instalada).
- **Hilo:** test de las slides fantasma (solo los títulos cuentan el argumento).
- **Ejercicios:** cada hands on trae duración, herramienta y enunciado de una frase.

## Informe

Una lista corta: problemas arreglados, problemas abiertos con su slide y qué `TODO(autor)` quedan. No des el trabajo por terminado con problemas abiertos sin decirlo.
