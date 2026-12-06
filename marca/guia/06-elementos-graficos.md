# 6. Elementos gráficos

Los recursos que hacen que algo "parezca THC" además del color y la fuente.

## Dos registros

La marca tiene dos maneras de construir superficies. Una pieza usa una, no las mezcla.

| | Expresivo | Editorial |
| --- | --- | --- |
| Para | Web, landings, campañas, redes, emails | Presentaciones, documentos, materiales de formación |
| Bordes | 2 px sólidos verde oscuro (1,5 px en elementos pequeños) | Ninguno; separación por color de fondo y espacio |
| Sombras | Sólidas desplazadas, sin difuminado: `5px 5px 0` verde oscuro; lima para destacar; rosa para lo elegido | Ninguna |
| Esquinas | Rectas (radio 0) | Rectas o 16 px en cajas y fotos |
| Origen | La web (no está en el Figma) | Ejemplos del Figma y tema de slides |

En ningún registro: sombras difuminadas, degradados de color, efectos de cristal o brillo.

## Subrayado de rotulador

Una o dos palabras del titular llevan una franja lima detrás, como un rotulador fluorescente.

```css
.destacado { background: linear-gradient(transparent 62%, var(--thc-lima) 62% 92%, transparent 92%); }
```

- Una por titular. Sobre verde oscuro no hay franja: la palabra va en lima.

## Trazo corto

Un trazo de rotulador de ~40 px (lima o rosa) encima del kicker o del título de una portada. Ver `referencias/07-ejemplo-portada-oscura.jpg`.

## Manuscrito

Permanent Marker como kicker, anotación o pregunta. Reglas en `03-tipografia.md`.

## Pegatina

Etiqueta pequeña en amarillo (o rosa con texto blanco), texto en Permanent Marker en mayúsculas, recta (los textos nunca se giran). Para avisos cortos: "Nueva edición", "Últimas plazas". Una por pieza.

## Sticky

Nota adhesiva rectangular en amarillo pálido `#FFF3B0` con sombra suave mínima, recta. Solo en el registro editorial, para ideas sueltas, barreras o huecos ("?" en rosa). `#FFF3B0` no es un color de marca: solo existe para este elemento.

## Marco dibujado

Recuadro a mano alrededor de un retrato o una captura, en lima o rosa, ligeramente torcido. Acompaña al layout de persona.

## Garabatos e ilustraciones

En `08-ilustraciones.md` (garabatos, garabatos de contorno e ilustraciones de línea).
