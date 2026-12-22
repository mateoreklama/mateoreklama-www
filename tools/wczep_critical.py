#!/usr/bin/env python3
"""Krytyczny CSS dla wzoru: python3 tools/wczep_critical.py <korzeń> <repo-strony> [demo/calowka/rozbudowana]
Do <style> trafiają reguły z pierwszego ekranu, pełny style.css ładuje main.js (link[data-full-css]).
Reguły i JS z tools/critical_css.py repo strony; hashe dopisywane do style-src w <repo-strony>/src/.htaccess."""
import base64, functools, gzip, hashlib, http.server, re, subprocess, sys, tempfile, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

root, repo = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
rel = sys.argv[3] if len(sys.argv) > 3 else "demo/calowka/rozbudowana"
tool = (repo / "tools" / "critical_css.py").read_text(encoding="utf-8")
JS_MARK, JS_OUT = (re.search(n + r' = r"""(.*?)"""', tool, re.S).group(1) for n in ("JS_MARK", "JS_OUT"))
LINK = re.compile(r'<link rel="stylesheet" href="(/' + rel + r'/assets/style\.css\?v=[a-f0-9]+)">')

class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(root)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
hashes = []
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    for f in sorted((root / rel).glob("*.html")):
        html = f.read_text(encoding="utf-8")
        m = LINK.search(html)
        pg = br.new_page(viewport={"width": 390, "height": 844}, java_script_enabled=True, reduced_motion="reduce")
        pg.goto(f"http://127.0.0.1:{srv.server_port}/{rel}/{f.name}"); pg.wait_for_timeout(600)
        pg.evaluate(JS_MARK); pg.set_viewport_size({"width": 1440, "height": 900}); pg.wait_for_timeout(300); pg.evaluate(JS_MARK)
        css = pg.evaluate(JS_OUT); pg.close()
        css = re.sub(r'url\("?https?://127\.0\.0\.1:\d+(/[^")]+)"?\)', r'url("\1")', css)
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d, "in.css"), Path(d, "out.css"); a.write_text(css, encoding="utf-8")
            subprocess.run(["npx", "-y", "lightningcss-cli", "--minify", str(a), "-o", str(b)], check=True, capture_output=True)
            css = b.read_text(encoding="utf-8").strip()
        # ruch (keyframes i animacje) też w krytycznym: inaczej wejście hero startuje dopiero po pełnym arkuszu
        full = (root / m.group(1).split("?")[0].lstrip("/")).read_text(encoding="utf-8")
        href = m.group(1)
        block = (f'<style>{css}</style><link rel="stylesheet" href="{href}" media="print" data-full-css>'
                 f'<noscript><link rel="stylesheet" href="{href}"></noscript>')
        f.write_text(html[:m.start()] + block + html[m.end():], encoding="utf-8")
        hashes.append("'sha256-" + base64.b64encode(hashlib.sha256(css.encode()).digest()).decode() + "'")
        print(f"{f.name}: krytyczny {len(css.encode())/1000:.1f} KB (gzip {len(gzip.compress(css.encode(), 9))/1000:.1f}), pełny w tle {len(full.encode())/1000:.1f} KB")
    br.close()
ht = repo / "src" / ".htaccess"; t = ht.read_text(encoding="utf-8")
nowe = " ".join(h for h in hashes if h not in t)
if nowe:
    ht.write_text(re.sub(r"(style-src 'self'(?: 'sha256-[A-Za-z0-9+/=]+')*)", lambda m: m.group(1) + " " + nowe, t, count=1), encoding="utf-8")
