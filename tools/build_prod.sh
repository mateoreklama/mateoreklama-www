#!/usr/bin/env bash
# Buduje paczkę do wysyłki na serwer w katalogu tymczasowym (projekt zostaje nietknięty).
# Użycie: tools/build_prod.sh [TOKEN]
#   z TOKEN  = tryb zaślepki: publicznie "strona w przygotowaniu" (503), pełna strona po linku ?podglad=TOKEN
#   bez tokena = strona publiczna
# Domena (dla ciasteczka podglądu) jest brana z <link rel="canonical"> w src/index.html.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${OUT:-/tmp/prod}"
TOKEN="${1:-}"
rm -rf "$OUT" && mkdir -p "$OUT"
tar -C "$ROOT" --exclude=node_modules --exclude=.git -cf - . | tar -C "$OUT" -xf -
cd "$OUT"
rm -f src/middleware.js  # bramka tylko dla podglądu na Vercel
DOMAIN="$(grep -o 'rel="canonical" href="https://[^/"]*' src/index.html | sed 's#.*https://##' | head -1)"
if [ -n "$TOKEN" ]; then
python3 -I - "$TOKEN" "$DOMAIN" <<'PY'
import sys, pathlib
tok, dom = sys.argv[1], sys.argv[2]
p = pathlib.Path("src/.htaccess"); s = p.read_text(encoding="utf-8")
gate = f"""
  # ===== ZASŁEPKA (usuń cały ten blok, żeby opublikować stronę) =====
  RewriteCond %{{QUERY_STRING}} (^|&)podglad={tok}(&|$)
  RewriteRule ^$ - [CO=podglad:{tok}:{dom}:43200:/:secure:httponly,L]
  RewriteCond %{{HTTP_COOKIE}} !(^|;\\s*)podglad={tok}(;|$)
  RewriteCond %{{REQUEST_URI}} !^/(zaslepka\\.html|assets/|favicon\\.svg|apple-touch-icon\\.png|site\\.webmanifest|robots\\.txt)
  RewriteRule ^ - [R=503,L]
  # ===== koniec zaślepki =====
"""
marker = "  # [ZASLEPKA-MARKER]"
assert marker in s, "brak znacznika [ZASLEPKA-MARKER] w src/.htaccess"
s = s.replace(marker, gate + "\n" + marker, 1)
s = s.replace("ErrorDocument 404 /404.html", "ErrorDocument 404 /404.html\nErrorDocument 503 /zaslepka.html", 1)
p.write_text(s, encoding="utf-8")
PY
fi
python3 tools/check_site.py src | tail -1
rm -f "$OUT.zip" && (cd "$OUT/src" && zip -qr -X "$OUT.zip" . -x "*.DS_Store")
echo "Paczka: $OUT.zip"
