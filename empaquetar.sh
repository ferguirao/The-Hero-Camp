#!/usr/bin/env bash
# Genera un .zip por skill en dist/ para subirlo a claude.ai
# Las skills de marca/skills/ llevan dentro una copia de la carpeta marca/ (sin skills, el plugin ni el PDF de referencia, que es para personas).
set -e
cd "$(dirname "$0")"
python3 scripts/sincronizar-plantillas.py
raiz="$PWD"
rm -rf dist && mkdir -p dist
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

for d in marca/skills/*/; do
  n=$(basename "$d")
  mkdir -p "$tmp/$n/marca"
  cp -R "$d". "$tmp/$n/"
  (cd marca && tar cf - --exclude=skills --exclude=.claude-plugin --exclude=referencia --exclude=.DS_Store --exclude=__MACOSX --exclude=ejemplos/fuente --exclude=iconos/fuente-hoja.html .) | (cd "$tmp/$n/marca" && tar xf -)
  # claude.ai admite como mucho 200 archivos por zip: los SVG sueltos de iconos y
  # garabatos principales van en un sprite por familia (extraer-svg.py los saca).
  m="$tmp/$n/marca"
  for fam in light regular; do
    python3 scripts/hacer-sprite.py "$m/iconos/$fam" "$m/iconos/$fam.svg" >/dev/null
    rm -r "$m/iconos/$fam"
  done
  python3 scripts/hacer-sprite.py "$m/ilustraciones" "$m/ilustraciones/principal.svg.tmp" >/dev/null
  rm "$m"/ilustraciones/*.svg && mv "$m/ilustraciones/principal.svg.tmp" "$m/ilustraciones/principal.svg"
  (cd "$tmp" && zip -qrD "$raiz/dist/$n.zip" "$n" -x '*.DS_Store' '*__MACOSX*')
done

for d in plugins/*/skills/*/; do
  n=$(basename "$d")
  (cd "$(dirname "$d")" && zip -qrD "$raiz/dist/$n.zip" "$n" -x '*.DS_Store' '*__MACOSX*')
done

# claude.ai rechaza un zip con rutas que lleven caracteres fuera de [A-Za-z0-9._-]
# (corchetes, comas, espacios, acentos...). Falla si queda alguna.
malas=0
for z in dist/*.zip; do
  if rutas=$(zipinfo -1 "$z" | LC_ALL=C grep -vE '^[A-Za-z0-9._/-]+$'); then
    echo "ERROR: $z tiene rutas con caracteres no válidos:" >&2
    echo "$rutas" | sed 's/^/  /' >&2
    malas=1
  fi
  total=$(zipinfo -1 "$z" | wc -l)
  if [ "$total" -gt 200 ]; then
    echo "ERROR: $z tiene $total archivos y claude.ai admite como mucho 200" >&2
    malas=1
  fi
  if zipinfo -1 "$z" | grep -qE '(^|/)(__MACOSX|\.DS_Store)(/|$)'; then
    echo "ERROR: $z lleva entradas de macOS (__MACOSX o .DS_Store)" >&2
    malas=1
  fi
done
[ "$malas" -eq 0 ] || exit 1
for z in dist/*.zip; do echo "$(du -h "$z" | cut -f1) $(zipinfo -1 "$z" | wc -l) archivos  $z"; done
