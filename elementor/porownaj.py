#!/usr/bin/env python3
"""Porównanie oryginału (src/) z próbnym WordPressem: nagłówek, hero, stopka.
python3 elementor/porownaj.py KATALOG [adres_oryginalu] [adres_wp]
Wymaga działających: python3 -m http.server 8000 -d src  oraz  test.py ... --serwuj"""
import json, re, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
A = sys.argv[2] if len(sys.argv) > 2 else "http://127.0.0.1:8000/"
B = sys.argv[3] if len(sys.argv) > 3 else "http://127.0.0.1:9400/strona-glowna-wlacznik/"
WIDOKI = [(1440, 900), (1366, 768), (1024, 768), (768, 900), (390, 844), (320, 700)]
# elementy porównywane 1:1 (ramka i typografia)
SEL = [".nag", ".nag .marka", ".nag .mn-l", ".nag .mn-dd", ".nag .nav-toggle", ".hero", ".noc", ".tx", ".tx h1", ".tx .r", ".px", ".px-s button", ".px-z",
       ".sp", ".okno", ".okno-b span", ".tel", ".sp-p a", ".stopka", ".szyld", ".szyld a", ".stopka .sto", ".stopka .marka", ".stopka address", ".stopka address p",
       ".noc .sw", ".stopka address a", ".stopka nav ul", ".stopka li a", ".prawa"]
EXTRA = {".tx lead": (".tx>p", ".tx .hero-lead p"), "przycisk": (".tx .r .b", ".tx .r .b .elementor-button")}
JS = """([pary, strona]) => Object.fromEntries(pary.map(([n, a, b]) => {
  const els = [...document.querySelectorAll(strona ? b : a)];
  return [n, els.map(e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e), wys = e.closest('.stopka') ? document.querySelector('.stopka').getBoundingClientRect().top : 0;
    return {box: [r.x, r.y - wys, r.width, r.height].map(Math.round), font: [s.fontFamily, s.fontSize, s.fontWeight, s.fontStretch, s.lineHeight, s.letterSpacing], kolor: s.color, tlo: s.backgroundColor, cien: s.boxShadow, ramka: s.borderTopWidth, widocznosc: s.opacity,
      przed: e.closest("address") ? "" : ["::before", "::after"].map(q => { const c = getComputedStyle(e, q); return c.content === 'none' ? '' : [c.width, c.height, c.borderLeftWidth, c.borderRightWidth].join(' '); })}; })];
}))"""
TEKST = """(s) => { const e = document.querySelector(s); return e ? e.textContent.replace(/\\s+/g, '') : null }"""
pary = [(s, s, s) for s in SEL] + [(n, a, b) for n, (a, b) in EXTRA.items()]

def otworz(br, url, w, h, ruch="reduce"):
    pg = br.new_page(viewport={"width": w, "height": h}, reduced_motion=ruch)
    bledy = []
    pg.on("console", lambda m: bledy.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: bledy.append(str(e)))
    pg.goto(url, wait_until="load", timeout=120000)
    pg.evaluate("async () => { await document.fonts.ready }")
    pg.wait_for_timeout(700)
    return pg, bledy

def zrzuty(pg, w, etykieta):
    pliki = {}
    pg.evaluate("scrollTo(0,0)")
    for stan in ("szyld", "www"):
        if stan == "www":
            pg.click(".px-s [data-p=www]"); pg.mouse.move(0, 0)
            pg.evaluate("document.activeElement.blur()")
            pg.wait_for_function("[...document.querySelectorAll('.sp-k.on img')].every(i => i.complete && i.naturalWidth > 1)", timeout=30000)
            pg.wait_for_timeout(1200)
        pliki[stan] = OUT / f"{etykieta}-hero-{stan}-{w}.png"
        pg.screenshot(path=str(pliki[stan]))
    pg.evaluate("document.querySelector('.stopka').scrollIntoView()"); pg.wait_for_timeout(300)
    pliki["stopka"] = OUT / f"{etykieta}-stopka-{w}.png"
    pg.locator(".stopka").screenshot(path=str(pliki["stopka"]))
    return pliki

def inne_piksele(a, b):
    x, y = Image.open(a).convert("RGB"), Image.open(b).convert("RGB")
    if x.size != y.size: return f"rozmiar {x.size} / {y.size}"
    m = ImageChops.difference(x, y).convert("L").point(lambda v: 255 if v > 24 else 0)
    return "%.3f%% %s" % (100 * m.histogram()[255] / (x.width * x.height), m.getbbox() or "")

def obok(a, b, cel):
    x, y = Image.open(a).convert("RGB"), Image.open(b).convert("RGB")
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24 if x.width > 600 else 18)
    o = Image.new("RGB", (x.width + y.width + 24, max(x.height, y.height) + 48), (255, 0, 140))
    d = ImageDraw.Draw(o); d.rectangle([0, 0, o.width, 47], fill=(255, 255, 255))
    d.text((12, 8), "ORYGINAŁ (HTML)", fill=(0, 0, 0), font=f); d.text((x.width + 36, 8), "WORDPRESS + ELEMENTOR", fill=(0, 0, 0), font=f)
    o.paste(x, (0, 48)); o.paste(y, (x.width + 24, 48)); o.save(cel)

raport = {}
with sync_playwright() as p:
    br = p.chromium.launch()
    for w, h in WIDOKI:
        a, _ = otworz(br, A, w, h); b, bledy = otworz(br, B, w, h)
        ra, rb = a.evaluate(JS, [pary, 0]), b.evaluate(JS, [pary, 1])
        roznice = []
        for n, _, _ in pary:
            if len(ra[n]) != len(rb[n]): roznice.append(f"{n}: liczba {len(ra[n])} / {len(rb[n])}"); continue
            for i, (x, y) in enumerate(zip(ra[n], rb[n])):
                for k in x:
                    if k == "box":
                        if x["box"][2] and max(abs(m - q) for m, q in zip(x[k], y[k])) > 2: roznice.append(f"{n}[{i}] box {x[k]} / {y[k]}")
                    elif x[k] != y[k] and x["box"][2]: roznice.append(f"{n}[{i}] {k}: {x[k]} / {y[k]}")
        for s in (".nag", ".noc", ".tx", ".sp", ".stopka"):
            ta, tb = a.evaluate(TEKST, s), b.evaluate(TEKST, s)
            if ta != tb: roznice.append(f"tekst {s}: {ta} / {tb}")
        r = {"wys": {s: [pg.evaluate(f"document.querySelector('{s}').offsetHeight") for pg in (a, b)] for s in (".nag", ".hero", ".stopka")},
             "w_bok": b.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth"),
             "h1": b.evaluate("document.querySelectorAll('h1').length"), "roznice": roznice, "bledy_konsoli": bledy}
        if w in (1440, 390):
            za, zb = zrzuty(a, w, "a"), zrzuty(b, w, "b")
            r["piksele"] = {k: inne_piksele(za[k], zb[k]) for k in za}
            for k in za: obok(za[k], zb[k], OUT / f"porownanie-{k}-{w}.png")
            print(w, "piksele inne:", r["piksele"])
        raport[w] = r
        print(w, "wys", r["wys"], "w_bok", r["w_bok"], "h1", r["h1"], "błędy", bledy[:3], "różnic", len(roznice))
        for x in roznice[:14]: print("   ", x[:260])
        a.close(); b.close()
    br.close()
(OUT / "raport.json").write_text(json.dumps(raport, ensure_ascii=False, indent=1))
