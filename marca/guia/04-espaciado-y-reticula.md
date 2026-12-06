# 4. Espaciado y retícula

> El Figma no fija espaciados. Esta escala está decidida (`decisiones.md`, punto 4), coherente con la web y con las piezas del Figma. Tokens `--espacio-*` en `tokens/tokens.css`.

## Escala

Base de 4 px. Usa solo estos valores.

| Token | px | Para qué |
| --- | --- | --- |
| `--espacio-1` | 4 | Entre icono y texto pegados |
| `--espacio-2` | 8 | Dentro de etiquetas y chips |
| `--espacio-3` | 12 | Entre líneas de una lista compacta |
| `--espacio-4` | 16 | Entre párrafos; padding de botones |
| `--espacio-5` | 24 | Padding de tarjetas; separación de rejilla |
| `--espacio-6` | 32 | Entre titular y contenido |
| `--espacio-7` | 48 | Entre bloques dentro de una sección |
| `--espacio-8` | 64 | Márgenes de slide y de pieza de redes |
| `--espacio-9` | 96 | Entre secciones de una web |
| `--espacio-10` | 128 | Respiro de portadas |

En formatos grandes (slides 1920 px, redes 1080 px) multiplica la escala por el mismo factor que la tipografía (`05-formatos-y-layouts.md`), no inventes valores nuevos.

## Principios

- **Mucho blanco.** El blanco es el color dominante (~30 %) y también el espacio vacío. Una pieza apretada no es THC.
- **Proximidad:** lo que va junto, más cerca entre sí que de lo demás. Titular y su subtítulo, 8–16; titular y contenido, 32.
- **Un eje de alineación:** todo alineado a un borde izquierdo común salvo que la pieza sea simétrica.
- **Márgenes iguales** en los cuatro lados de una pieza cerrada (slide, post, tarjeta).

## Retícula

| Formato | Columnas | Margen | Medianil |
| --- | --- | --- | --- |
| Web escritorio | 12, contenedor máx. 1240 px | 32–64 px | 24 px |
| Web móvil | 4 | 20 px | 16 px |
| Slide 1920 × 1080 | 12 | 120 px laterales, 96 px arriba/abajo | 32 px |
| Post 1080 × 1350 / 1080 × 1080 | 6 | 88 px | 24 px |
| A4 | 6 | 20 mm | 5 mm |

- Las zonas de logo, kicker y notas al pie son fijas en cada formato (ver layouts): siempre en el mismo sitio.
- Las fotos se alinean a la retícula o sangran hasta el borde, nunca "flotan" a medias.
