#!/usr/bin/env python3
"""Zrzuty każdego podkreślonego nagłówka (1440, 390) i kontrola, czy nie wychodzi poza ekran. python3 tools/wczep_podkr.py <repo>/src <wyjście>"""
import functools, http.server, sys, threading
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def translate_path(self, p):
        t = super().translate_path(p); return t if Path(t).exists() or not Path(t + ".html").exists() else t + ".html"
s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=sys.argv[1])); threading.Thread(target=s.serve_forever, daemon=True).start()
out = Path(sys.argv[2]); out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for w, h in ((1440, 900), (390, 844)):
        files = []
        for page in ("", "kuchnie-na-wymiar-lodz"):
            pg = b.new_page(viewport={"width": w, "height": h}, reduced_motion="reduce")
            pg.goto(f"http://127.0.0.1:{s.server_port}/demo/calowka/rozbudowana/{page}", wait_until="networkidle")
            for i, el in enumerate(pg.locator("h2:has(.h-podkr)").all()):
                el.scroll_into_view_if_needed(); pg.wait_for_timeout(200)
                r = el.locator(".h-podkr").bounding_box()
                print(w, page or "index", el.inner_text().replace("\n", " "), "OK" if r["x"] >= 0 and r["x"] + r["width"] <= w else "WYCHODZI")
                f = out / f"{w}-{len(files)}.png"; bb = el.bounding_box()
                pg.screenshot(path=str(f), clip={"x": 0, "y": max(0, bb["y"] - 12), "width": w, "height": bb["height"] + 36}); files.append(f)
            pg.close()
        ims = [Image.open(f) for f in files]; sheet = Image.new("RGB", (w, sum(i.height + 6 for i in ims)), (255, 0, 255)); y = 0
        for im in ims: sheet.paste(im, (0, y)); y += im.height + 6
        if w > 500: sheet = sheet.resize((w // 2, sheet.height // 2))
        sheet.save(out / f"podkr-{w}.png")
    b.close()
