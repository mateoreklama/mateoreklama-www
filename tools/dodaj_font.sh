#!/usr/bin/env bash
# Dodaje dowolny font OFL z fontsource do projekt/fonty/ (tylko woff2 latin i latin-ext, potrzebne dla polskich znaków).
# Użycie: bash tools/dodaj_font.sh fraunces      (najpierw wariant variable, potem statyczny 400 i 700)
# Potem w kierunku: @font-face z url("/assets/fonts/<plik>.woff2"); generator skopiuje tylko użyte pliki.
set -euo pipefail
nazwa="${1:?podaj nazwę z fontsource, np. fraunces}"
kat="$(cd "$(dirname "$0")/.." && pwd)/projekt/fonty"; tmp="$(mktemp -d)"; mkdir -p "$kat"
cd "$tmp"
for pkg in "@fontsource-variable/$nazwa" "@fontsource/$nazwa"; do
  if npm pack "$pkg" --silent >/dev/null 2>&1; then tar -xzf ./*.tgz; break; fi
done
[ -d package/files ] || { echo "Nie znaleziono fontu: $nazwa" >&2; exit 1; }
n=0
for f in package/files/"$nazwa"-latin-wght-normal.woff2 package/files/"$nazwa"-latin-ext-wght-normal.woff2 package/files/"$nazwa"-latin-{400,700}-normal.woff2 package/files/"$nazwa"-latin-ext-{400,700}-normal.woff2; do
  [ -f "$f" ] && cp "$f" "$kat/" && n=$((n+1)) && echo "dodano $(basename "$f")"
done
[ "$n" -gt 0 ] || { echo "Brak plików latin w paczce" >&2; exit 1; }
