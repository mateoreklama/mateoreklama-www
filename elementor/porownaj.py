#!/usr/bin/env python3
"""Porównuje src/index.html (port 8000) z próbnym WordPressem (port 9400): plan v2, punkt 8 dla nagłówka, hero i stopki.
python3 elementor/porownaj.py KATALOG"""
import json, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

A, B = "http://127.0.0.1:8000/", "http://127.0.0.1:9400/strona-glowna-wlacznik/"
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
SEK = {"nagłówek": ["header.site-header", ".wl-nag"], "hero": [".hero", ".wl-hero"], "stopka": ["footer.stopka", ".wl-stopka"]}
STYLE = {"H1": [".tx h1", ".wl-tx h1"], "lead": [".tx>p", ".wl-lead p"], "przycisk": [".tx .b", ".wl-b .elementor-button"],
         "przełącznik": [".px-s button", ".px-s button"], "telefon": [".szyld a", ".wl-szyld a"], "link stopki": [".sto nav a", ".wl-nav a"],
         "prawa": [".prawa", ".wl-prawa"]}
JS = """([sek, style, i]) => {
 const h = {}, st = {}, tx = {};
 for (const [n, s] of Object.entries(sek)) { const e = document.querySelector(s[i]); h[n] = Math.round(e.getBoundingClientRect().height);
   tx[n] = [...e.querySelectorAll('h1,h2,p,a,button,address')].map(x => x.innerText).join('').replace(/\\s+/g, ''); }
 for (const [n, s] of Object.entries(style)) { const e = document.querySelector(s[i]); if (!e) { st[n] = 'BRAK'; continue; } const c = getComputedStyle(e), r = e.getBoundingClientRect();
   st[n] = [c.fontFamily.split(',')[0].replace(/"/g, ''), c.fontWeight, c.fontSize, c.color, Math.round(r.x), Math.round(r.y - (n === 'telefon' || n === 'link stopki' || n === 'prawa' ? document.querySelector(sek.stopka[i]).getBoundingClientRect().y : 0)), Math.round(r.width), Math.round(r.height)]; }
 return {h, st, tx, bok: document.documentElement.scrollWidth - innerWidth, h1: document.querySelectorAll('h1').length}; }"""
FAM = {"Arc": "WL Archivo Expanded", "Fam": "WL Familjen"}
axe = Path("/tmp/axe/node_modules/axe-core/axe.min.js")
with sync_playwright() as p:
    br = p.chromium.launch()
    for w in (1440, 1366, 1024, 768, 390, 320):
        h = {390: 844, 320: 700, 1366: 768, 1024: 768}.get(w, 900)
        r, errs = [], []
        for i, u in enumerate((A, B)):
            g = br.new_page(viewport={"width": w, "height": h}, reduced_motion="reduce")
            g.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            g.goto(u); g.wait_for_timeout(1200)
            r.append(g.evaluate(JS, [SEK, STYLE, i]))
            if i and axe.exists() and w in (1440, 390):
                g.add_script_tag(path=str(axe))
                print(w, "axe", g.evaluate("async()=>(await axe.run()).violations.map(v=>v.id+' '+v.nodes.map(n=>n.target.join(' ')).slice(0,2).join(' | '))"))
            g.close()
        a, b = r
        print(w, "wys", {n: [a["h"][n], b["h"][n]] for n in SEK}, "bok", b["bok"], "H1", b["h1"], "błędy", errs[:3])
        for n in STYLE:
            x, y = a["st"][n], b["st"][n]
            x = [FAM.get(x[0], x[0])] + x[1:]
            rozne = x[:3] != y[:3] or any(abs(m - k) > 3 for m, k in zip(x[4:], y[4:]))
            if rozne: print("   ", n, "\n      html", x, "\n      el  ", y)
        for n in SEK:
            if a["tx"][n] != b["tx"][n]: print("    tekst", n, "\n      html", a["tx"][n][:300], "\n      el  ", b["tx"][n][:300])
    # zmiana globalnego żółtego ma przemalować wszystkie żółte miejsca
    g = br.new_page(viewport={"width": 1440, "height": 900}, reduced_motion="reduce"); g.goto(B); g.wait_for_timeout(800)
    g.add_style_tag(content="body,body *{--e-global-color-wlzolty:#19A7FF!important}")
    g.wait_for_timeout(500); g.screenshot(path=str(out / "niebieski-hero.png"))
    g.query_selector("footer").screenshot(path=str(out / "niebieski-stopka.png"))
    g.click("[data-p=www]"); g.wait_for_timeout(900); g.screenshot(path=str(out / "niebieski-www.png"))
    br.close()
    # WebKit: menu przełącznika i wysokości
    wk = p.webkit.launch()
    for w in (1440, 390):
        g = wk.new_page(viewport={"width": w, "height": 900 if w > 800 else 844}, reduced_motion="reduce"); e = []
        g.on("pageerror", lambda x: e.append(str(x))); g.goto(B); g.wait_for_timeout(1500)
        g.click("[data-p=www]"); g.wait_for_timeout(500)
        print("webkit", w, g.evaluate("[document.getElementById('hero').dataset.s, Math.round(document.getElementById('hero').offsetHeight), document.documentElement.scrollWidth-innerWidth]"), e)
    wk.close()
