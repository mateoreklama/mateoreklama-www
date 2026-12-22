#!/usr/bin/env python3
"""Test dostępności (axe-core, WCAG 2.2 AA) i zrzuty ekranu 1440/390 px.
Użycie: python3 tools/axe_and_shots.py src out_dir path/to/axe.min.js"""
import http.server, json, sys, threading, functools
from pathlib import Path
from playwright.sync_api import sync_playwright

root, out, axe = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).read_text()
out.mkdir(parents=True, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
H = functools.partial(Q, directory=str(root))
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8765), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    for page_file in sorted(root.rglob("*.html")):
        for w, h in ((1440, 900), (390, 844)):
            # axe bada stan końcowy: przy ograniczonym ruchu animacje (także z opacity) są wyłączone (decyzja 2026-12-21)
            pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1, reduced_motion="reduce" if w == 1440 else "no-preference")
            pg.goto(f"http://127.0.0.1:8765/{page_file.relative_to(root).as_posix()}", wait_until="networkidle")
            pg.evaluate("document.querySelectorAll('[data-reveal]').forEach(e=>e.classList.add('is-visible'))")
            pg.wait_for_timeout(800)  # koniec animacji pojawiania
            if w == 1440:
                pg.add_script_tag(content=axe)
                res = pg.evaluate("""async () => (await axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}})).violations
                    .map(v => ({id: v.id, impact: v.impact, help: v.help, n: v.nodes.length, target: v.nodes[0].target}))""")
                for v in res:
                    bad += 1
                    print(f"  AXE {page_file.name}: [{v['impact']}] {v['id']} - {v['help']} ({v['n']}x) {v['target']}")
            if page_file.name == "index.html":
                pg.wait_for_timeout(400)
                pg.screenshot(path=str(out / f"index-{w}.png"), full_page=True)
            pg.close()
    b.close()
srv.shutdown()
print(f"axe: naruszeń {bad}")
sys.exit(1 if bad else 0)
