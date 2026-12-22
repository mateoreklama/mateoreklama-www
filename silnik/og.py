#!/usr/bin/env python3
"""OG 1200x630, favicon.svg i ikony PNG z danych projektu (Playwright).
Użycie: python3 silnik/og.py   (czyta projekt/strona.json, kierunek, projekt/logo.svg, zdjęcie hero)"""
import io, json, re
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
R = Path(__file__).resolve().parent.parent
S = json.loads((R / "projekt/strona.json").read_text(encoding="utf-8"))
k = (R / "kierunki" / f"{S['kierunek']}.css").read_text(encoding="utf-8")
tok = dict(re.findall(r"(--c-[a-z-]+):\s*(#[0-9a-fA-F]{6})", k))
def _face(b):
    def r(m):
        n = m.group(1); d = "projekt/fonty" if (R / "projekt/fonty" / n).exists() else "biblioteka/fonty"
        return f'url("file://{R}/{d}/{n}")'
    return re.sub(r'url\("/assets/fonts/([^"]+)"\)', r, b)
faces = "".join(_face(b) for b in re.findall(r"@font-face\s*\{[^}]*\}", k))
wh = (re.search(r"--w-head:\s*(\d+)", k) or [None, "700"])[1]
fh, fb = re.search(r'--f-head:\s*"([^"]+)"', k).group(1), re.search(r'--f-body:\s*"([^"]+)"', k).group(1)
hero = next(s for s in S["strony"]["index"]["sekcje"] if s.get("foto"))["foto"]
img = sorted((R / "src/assets/img").glob(f"{hero}-1600.webp")) or sorted((R / "src/assets/img").glob(f"{hero}-*.webp"))
logo = (R / "projekt/logo.svg").read_text().replace('class="logo__mark"', '')
f = S["firma"]; p = S["strony"]["index"]
html = f"""<!doctype html><meta charset=utf-8><style>{faces}:root{{--c-accent:{tok['--c-accent']};--c-brand:{tok['--c-brand']}}}*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;position:relative;overflow:hidden;background:{tok['--c-dark']};color:{tok['--c-dark-ink']};font-family:"{fb}"}}
.i{{position:absolute;inset:0;background:url(file://{img[-1]}) 70% 50%/cover}}.g{{position:absolute;inset:0;background:linear-gradient(90deg,{tok['--c-dark']}f0 0%,{tok['--c-dark']}99 45%,transparent 80%)}}
.t{{position:absolute;left:64px;top:60px;bottom:60px;display:flex;flex-direction:column;justify-content:space-between;width:640px}}
.l{{display:flex;align-items:center;gap:14px;font:{wh} 34px "{fh}";color:{tok['--c-dark-ink']}}}.l svg{{width:44px;height:44px}}
h1{{font:{wh} 96px/0.98 "{fh}";letter-spacing:-.035em}}p{{font-size:30px;margin-top:20px}}</style>
<div class=i></div><div class=g></div><div class=t><div class=l>{logo}{f['nazwa']}</div><div><h1>{re.sub(r'\[\[foto:[a-z0-9-]+\]\]\s*|[*_]', '', p['h1'])}</h1><p>{f['opis_stopka'].split('.')[1].strip()}</p></div></div>"""
(Path("/tmp") / "og.html").write_text(html, encoding="utf-8")
fav = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="{tok["--c-dark"]}"/>' + re.sub(r"</?svg[^>]*>", "", logo).replace("var(--c-accent)", tok["--c-accent"]).replace("currentColor", tok["--c-dark-ink"]) + "</svg>"
(R / "projekt/favicon.svg").write_text(fav)
with sync_playwright() as pw:
    b = pw.chromium.launch(args=["--allow-file-access-from-files"]); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto("file:///tmp/og.html"); pg.wait_for_timeout(700)
    Image.open(io.BytesIO(pg.screenshot())).convert("RGB").save(R / "projekt/og.jpg", quality=86)
    for s, n in ((180, "apple-touch-icon.png"), (192, "icon-192.png"), (512, "icon-512.png")):
        q = b.new_page(viewport={"width": s, "height": s}); q.set_content(f"<style>*{{margin:0}}svg{{width:{s}px;height:{s}px;display:block}}</style>" + fav); q.screenshot(path=str(R / "projekt" / n)); q.close()
    b.close()
print("OG i ikony gotowe")
