#!/usr/bin/env python3
"""Serwer podglądu z nagłówkami CSP i plansza zrzutów całej strony (ekran po ekranie).
Użycie: python3 tools/podglad.py out.jpg SZER WYS /adres/ [/adres2/ ...]
Każdy adres = jeden rząd (pierwsze 7 ekranów). Wypisuje przewijanie w poziomie i błędy konsoli."""
import functools, http.server, io, json, sys, threading
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parent.parent / "src"
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        for h in json.loads((R / "vercel.json").read_text())["headers"][0]["headers"]: self.send_header(h["key"], h["value"])
        super().end_headers()
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(R)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
out, w, h, adresy = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
tw = 300 if w > 600 else 200; th = int(h * tw / w); N = 7
plansza = Image.new("RGB", (N * (tw + 6), len(adresy) * (th + 6)), (255, 0, 255))
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    for r, a in enumerate(adresy):
        g = b.new_context(viewport={"width": w, "height": h}, is_mobile=w < 600, has_touch=w < 600).new_page(); bl = []
        g.on("console", lambda m: bl.append(m.text[:120]) if m.type == "error" else None); g.on("pageerror", lambda e: bl.append(str(e)[:120]))
        g.goto(f"http://127.0.0.1:{srv.server_port}{a}"); g.wait_for_timeout(1500)
        H_ = g.evaluate("document.documentElement.scrollHeight")
        for i in range(N):
            y = min(i * int(h * .9), H_ - h); g.evaluate("y=>scrollTo({top:y,behavior:'instant'})", y); g.wait_for_timeout(450)
            plansza.paste(Image.open(io.BytesIO(g.screenshot())).convert("RGB").resize((tw, th)), (i * (tw + 6), r * (th + 6)))
            if y >= H_ - h: break
        print(a, "wysokość", H_, "poziomo", g.evaluate("document.documentElement.scrollWidth-innerWidth"), "błędy", bl[:3]); g.close()
plansza.save(out, quality=85); print(out, plansza.size)
