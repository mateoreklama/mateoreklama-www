#!/usr/bin/env python3
"""axe na obu stronach wzoru, 1440 i 390, po przewinięciu; z CSP strony. python3 tools/wczep_axe.py <repo-strony> <axe.min.js>"""
import functools, http.server, re, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright
repo = Path(sys.argv[1]); axe = Path(sys.argv[2]).read_text()
csp = re.search(r'Content-Security-Policy "([^"]+)"', (repo / "src/.htaccess").read_text()).group(1)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def end_headers(self):
        self.send_header("Content-Security-Policy", csp); super().end_headers()
    def translate_path(self, p):
        t = super().translate_path(p)
        return t if Path(t).exists() or not Path(t + ".html").exists() else t + ".html"
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(repo / "src")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for page in ("", "kuchnie-na-wymiar-lodz"):
        for w, h in ((1440, 900), (390, 844)):
            c = b.new_context(viewport={"width": w, "height": h}, reduced_motion="reduce", bypass_csp=False)
            pg = c.new_page(); errs = []
            pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
            pg.goto(f"http://127.0.0.1:{srv.server_port}/demo/calowka/rozbudowana/{page}", wait_until="networkidle")
            errs_strony = list(errs)
            pg.evaluate(axe)
            res = pg.evaluate("""async () => (await axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}})).violations
                .map(v => ({id: v.id, help: v.help, n: v.nodes.length, t: v.nodes.slice(0,4).map(n => n.target[0] + ' ' + (n.any[0]?.data?.contrastRatio || ''))}))""")
            print(page or "index", w, "naruszeń", len(res), "błędy konsoli", len(errs_strony))
            for v in res: bad += 1; print("  ", v)
            for e in errs_strony[:5]: print("  !", e[:200])
            c.close()
    b.close()
sys.exit(1 if bad else 0)
