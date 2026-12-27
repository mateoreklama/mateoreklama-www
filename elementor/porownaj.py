#!/usr/bin/env python3
"""Porównuje src/index.html (port 8000) z próbnym WordPressem (port 9400): plan v2, punkt 8 dla nagłówka, hero i stopki.
python3 elementor/porownaj.py KATALOG"""
import json, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

A, B = "http://127.0.0.1:8000/", "http://127.0.0.1:9400/strona-glowna-wlacznik/"
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
SEK = {"nagłówek": ["header.site-header", ".wl-nag"], "hero": [".hero", ".wl-hero"], "stopka": ["footer.stopka", ".wl-stopka"],
       "usługi": ["section.ul", ".wl-uslugi"], "realizacje": ["section.re", ".wl-realizacje"], "opinie": ["section.op", ".wl-opinie"],
       "firma": ["section.fi", ".wl-firma"], "kroki": ["section.kr-s", ".wl-kroki"], "opieka": ["section.wo", ".wl-opieka"],
       "test": ["section.wy", ".wl-test"], "FAQ": ["section.fq", ".wl-faq"], "kontakt": ["section.ko", ".wl-kontakt"]}
STYLE = {"H1": [".tx h1", ".wl-tx h1"], "lead": [".tx>p", ".wl-lead p"], "przycisk": [".tx .b", ".wl-b .elementor-button"],
         "przełącznik": [".px-s button", ".px-s button"], "telefon": [".szyld a", ".wl-szyld a"], "link stopki": [".sto nav a", ".wl-nav a"],
         "prawa": [".prawa", ".wl-prawa"], "pauza": [".px-z", ".px-z"],
         "H2 usługi": [".ul h2", ".wl-uslugi h2"], "nazwa usługi": [".ul li>a>span", ".wl-uslugi .naz .elementor-heading-title"], "opis usługi": [".ul li small", ".wl-uslugi .op p"],
         "H2 realizacje": [".re h2", ".wl-realizacje h2"], "H2 opinie": [".op h2", ".wl-opinie h2"], "cytat": [".op blockquote", ".wl-opinie blockquote"],
         "H2 firma": [".fi h2", ".wl-firma h2"], "lead firmy": [".fi .lead", ".wl-firma .ld p"], "cena": [".fi .metka", ".wl-firma .metka"],
         "H2 kroki": [".kr-s h2", ".wl-kroki h2"], "H3 krok": [".kroki h3", ".wl-kroki h3"], "H2 opieka": [".wo h2", ".wl-opieka h2"],
         "H2 test": [".wy h2", ".wl-test h2"], "H2 faq": [".fq h2", ".wl-faq h2"], "pytanie": [".fq summary", ".wl-faq .e-n-accordion-item-title-text"],
         "H2 kontakt": [".ko h2", ".wl-kontakt h2"], "przycisk kontakt": [".ko .b", ".wl-kontakt .elementor-button"]}
JS = """([sek, style, i]) => {
 const h = {}, st = {}, tx = {};
 const cv = document.createElement('canvas').getContext('2d', {willReadFrequently: true});
 const hex = c => { cv.clearRect(0,0,1,1); cv.fillStyle = c; cv.fillRect(0,0,1,1); return [...cv.getImageData(0,0,1,1).data].slice(0,3).map(v => v.toString(16).padStart(2,'0')).join(''); };
 for (const [n, s] of Object.entries(sek)) { const e = document.querySelector(s[i]); if (!e) { h[n] = 'BRAK'; tx[n] = ''; continue; } h[n] = Math.round(e.getBoundingClientRect().height);
   tx[n] = [...e.querySelectorAll('h1,h2,h3,p,a,button,address,li,th,td,summary,blockquote,small')].filter(x => !x.parentElement.closest('h1,h2,h3,p,a,button,li,th,td,summary,blockquote')).map(x => x.textContent).join('').replace(/\\s+/g, ''); }
 for (const [n, s] of Object.entries(style)) { const e = document.querySelector(s[i]); if (!e) { st[n] = 'BRAK'; continue; } const c = getComputedStyle(e), r = e.getBoundingClientRect();
   const sk = e.closest('section,footer,header,.wl-stopka,.wl-nag'), o = sk ? sk.getBoundingClientRect() : {x:0,y:0};
   st[n] = [c.fontFamily.split(',')[0].replace(/"/g, ''), c.fontWeight, c.fontSize, hex(c.color), Math.round(r.x - o.x), Math.round(r.y - o.y), Math.round(r.width), Math.round(r.height)]; }
 return {h, st, tx, bok: document.documentElement.scrollWidth - innerWidth, h1: document.querySelectorAll('h1').length}; }"""
FAM = {"Arc": "WL Archivo Expanded", "Fam": "WL Familjen", "WL Archivo": "WL Archivo Expanded"}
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
            x = [FAM.get(x[0], x[0])] + x[1:]; y = [FAM.get(y[0], y[0])] + y[1:]
            rozne = x[:3] != y[:3] or x[3] != y[3] or any(abs(m - k) > 4 for m, k in zip(x[4:], y[4:]))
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
