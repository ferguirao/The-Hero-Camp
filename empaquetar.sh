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
  # Una skill de marca que no necesita la copia de marca/ (thc-entrenadores) lleva un archivo .sin-copia-de-marca
  if [ -f "$d/.sin-copia-de-marca" ]; then
    (cd marca/skills && zip -qr "$raiz/dist/$n.zip" "$n" -x "$n/.sin-copia-de-marca")
    continue
  fi
  mkdir -p "$tmp/$n/marca"
  cp -R "$d". "$tmp/$n/"
  (cd marca && tar cf - --exclude=skills --exclude=.claude-plugin --exclude=referencia --exclude=ejemplos/fuente --exclude=fuente-hoja.html .) | (cd "$tmp/$n/marca" && tar xf -)
  # claude.ai admite como mucho 200 archivos por skill: iconos y garabatos sueltos van en sprites
  # (un <symbol> por archivo; extraer-svg.py los saca sueltos)
  m="$tmp/$n/marca"
  for c in iconos/light iconos/regular; do
    python3 -I scripts/hacer-sprite.py "$m/$c" "$m/$c.svg" >/dev/null && rm -rf "$m/$c"
  done
  python3 -I scripts/hacer-sprite.py "$m/ilustraciones" "$m/ilustraciones/principal.svg.tmp" >/dev/null
  rm -f "$m"/ilustraciones/*.svg && mv "$m/ilustraciones/principal.svg.tmp" "$m/ilustraciones/principal.svg"
  (cd "$tmp" && zip -qr "$raiz/dist/$n.zip" "$n")
done

for d in plugins/*/skills/*/; do
  n=$(basename "$d")
  (cd "$(dirname "$d")" && zip -qr "$raiz/dist/$n.zip" "$n")
done
# Comprobación: límites de claude.ai al subir una skill
for z in dist/*.zip; do
  total=$(unzip -Z1 "$z" | grep -vc '/$' || true)
  [ "$total" -le 200 ] || { echo "ERROR: $z tiene $total archivos (máximo 200)"; exit 1; }
  if unzip -Z1 "$z" | LC_ALL=C grep -q '[^A-Za-z0-9._/-]'; then
    echo "ERROR: $z tiene rutas con caracteres no válidos:"; unzip -Z1 "$z" | LC_ALL=C grep '[^A-Za-z0-9._/-]'; exit 1
  fi
done
# Tamaño de cada zip (claude.ai no documenta un límite en MB; si una subida falla por tamaño, ver marca/fotografia/banco/README.md)
for z in dist/*.zip; do printf '%s  %s MB\n' "$z" "$(du -m "$z" | cut -f1)"; done
