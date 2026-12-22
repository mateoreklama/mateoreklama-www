#!/usr/bin/env python3
"""Zrzuty kolejnych ekranów: python3 tools/wczep_shots.py <katalog> <wyjście> [strona] [szerokość] [--nojs|--reduce]. Arkusz w <wyjście>/<nazwa>.jpg."""
import os, re, sys, functools, threading, http.server
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def end_headers(self):
        ht = os.environ.get("CSP_HTACCESS")   # test z prawdziwym CSP strony
        if ht: self.send_header("Content-Security-Policy", re.search(r'Content-Security-Policy "([^"]+)"', Path(ht).read_text()).group(1))
        super().end_headers()
    def translate_path(self, p):
        t = super().translate_path(p)
        return t if Path(t).exists() or not Path(t + ".html").exists() else t + ".html"

src, out = sys.argv[1], Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
page_ = sys.argv[3] if len(sys.argv) > 3 else "/"
w = int(sys.argv[4]) if len(sys.argv) > 4 else 1440
mode = sys.argv[5] if len(sys.argv) > 5 else ""
h = {1440: 900, 390: 844, 1024: 700, 1920: 1000}.get(w, 900)
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=src))
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    c = b.new_context(viewport={"width": w, "height": h}, java_script_enabled=mode != "--nojs", reduced_motion="reduce" if mode == "--reduce" else "no-preference")
    pg = c.new_page(); errs = []
    pg.on("console", lambda m: m.type in ("error", "warning") and errs.append(m.text))
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("response", lambda r: r.status >= 400 and errs.append(f"{r.status} {r.url}"))
    pg.goto(f"http://127.0.0.1:{srv.server_port}{page_}", wait_until="load")
    pg.wait_for_timeout(2800)
    total = pg.evaluate("document.documentElement.scrollHeight")
    shots, y = [], 0
    while True:
        pg.evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}})"); pg.wait_for_timeout(900)
        f = out / f"s{len(shots):02d}.png"; pg.screenshot(path=str(f)); shots.append(f)
        if y + h >= total or len(shots) > 40: break
        y += int(h * .9)
        total = pg.evaluate("document.documentElement.scrollHeight")
    print("wysokość", total, "ekrany", len(shots), "szer. dokumentu", pg.evaluate("document.documentElement.scrollWidth"))
    for e in errs[:10]: print("!", e)
    b.close()
k = 480 / w if w > 500 else .6
tw, th = int(w * k), int(h * k)
cols = 3 if w > 500 else 6
sheet = Image.new("RGB", (tw * cols + 6 * cols, (th + 16) * ((len(shots) + cols - 1) // cols)), (255, 0, 255))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(shots):
    x, yy = (i % cols) * (tw + 6), (i // cols) * (th + 16)
    sheet.paste(Image.open(f).convert("RGB").resize((tw, th), Image.LANCZOS), (x, yy)); d.text((x + 2, yy + th + 2), str(i), fill=(255, 255, 255))
name = f"{page_.strip('/').replace('/', '_') or 'index'}-{w}{mode}.jpg"
sheet.save(out / name, quality=82); print(out / name, sheet.size)
