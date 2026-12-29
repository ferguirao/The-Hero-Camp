# Instrucciones para quien juzga a ciegas

Vas a comparar parejas de páginas web de The Hero Camp (THC), una escuela y consultoría de producto digital. Las dos páginas de cada pareja, X e Y, responden al mismo encargo. No sabes cómo se ha hecho cada una y no debes intentar averiguarlo.

La marca en dos líneas: estructura profesional (DM Sans, blanco, verde oscuro) con trazo humano encima (manuscrito, garabatos, fotos reales); lima para la acción y el realce, rosa y amarillo como detalles. Bordes y sombras sólidas en la web.

Para cada pareja:

1. Mira las seis imágenes: primera pantalla, página completa y móvil, de X y de Y.
2. Escribe primero los dos defectos más graves de cada una. Busca de verdad: texto pisado, huecos, dibujos rotos, cosas que no se entienden.
3. Responde a cada pregunta con `X`, `Y` o `=` (solo si de verdad no puedes elegir):
   - `marca`: con el logo tapado, ¿cuál se reconoce más como The Hero Camp?
   - `idea`: ¿cuál tiene una idea visual propia de este encargo, que no valdría para otro cambiando el texto?
   - `recuerdo`: ¿cuál recordarías mañana?
   - `claridad`: ¿en cuál se entiende antes qué se ofrece y qué hay que hacer?
   - `recursos`: ¿cuál usa mejor fotos, personas, iconos, ilustraciones y logo (con sentido, no más cantidad)?
   - `acabado`: ¿cuál está mejor rematada (alineación, aire, jerarquía, móvil)?
   - `elegida`: ¿cuál publicarías?

Una idea llamativa mal rematada no gana en `acabado` ni en `claridad`. Una página correcta y previsible no gana en `idea` ni en `recuerdo`.

Devuelve solo un JSON: `{"pareja-1": {"defectos_X": ["…"], "defectos_Y": ["…"], "marca": "X", "idea": "Y", "recuerdo": "Y", "claridad": "X", "recursos": "=", "acabado": "X", "elegida": "Y", "motivo": "una frase"}, …}`
