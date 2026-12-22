#!/bin/sh
# Budowa wzoru Calówka. Użycie: sh tools/wczep_build.sh <katalog-wyjścia> <rozbudowana|firmowa|one-page> [--kontrola] (bez pola "wzor", do testów od korzenia)
set -e
cd "$(dirname "$0")/.."
python3 projekt/wczep/dane.py
python3 projekt/wczep/wersje.py
export PROJEKT_DIR="$PWD/projekt/wczep"
case "$2" in firmowa) J=firmowa.json;; one-page) J=onepage.json;; *) J=strona.json;; esac
STRONA_JSON="$PROJEKT_DIR/$J" python3 silnik/obrazy.py >/dev/null
if [ "$3" = "--kontrola" ]; then
  python3 -c "import json;d=json.load(open('$PROJEKT_DIR/$J'));d.pop('wzor');json.dump(d,open('/tmp/wczep-kontrola.json','w'),ensure_ascii=False)"
  STRONA_JSON=/tmp/wczep-kontrola.json WYJSCIE="$1" php silnik/build.php
else
  STRONA_JSON="$PROJEKT_DIR/$J" WYJSCIE="$1" php silnik/build.php
  python3 tools/wczep_purge.py "$1"
fi
# tylko zdjęcia używane w tej wersji
python3 - "$1" <<'PY'
import sys, re
from pathlib import Path
d = Path(sys.argv[1])
txt = "".join(f.read_text(encoding="utf-8") for f in d.rglob("*") if f.suffix in (".html", ".css", ".js", ".json", ".webmanifest"))
for f in (d / "assets" / "img").glob("*.webp"):
    if f.name not in txt: f.unlink()
for f in (d / "assets" / "img").glob("wior.svg"):
    if f.name not in txt: f.unlink()
PY
