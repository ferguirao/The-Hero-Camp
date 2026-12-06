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
  (cd marca && tar cf - --exclude=skills --exclude=.claude-plugin --exclude=referencia .) | (cd "$tmp/$n/marca" && tar xf -)
  (cd "$tmp" && zip -qr "$raiz/dist/$n.zip" "$n")
done

for d in plugins/*/skills/*/; do
  n=$(basename "$d")
  (cd "$(dirname "$d")" && zip -qr "$raiz/dist/$n.zip" "$n")
done
ls -1 dist
