#!/usr/bin/env python3
"""Dodatkowe kontrole stron statycznych (uzupełnienie check_site.py i axe_and_shots.py).
Użycie: python3 -I tools/kontrole_dodatkowe.py src [--bez-przegladarki]
Kody wyjścia: 1 gdy są BŁĘDY, uwagi (WARN) nie blokują.

Statyczne (HTML + CSS): sierotki, wielokropek, transition: all, outline:none, user-scalable,
div onclick, autofocus, brak scroll-margin-top, brak color-scheme, ikony bez nazwy.
Przeglądarka (Playwright): przepełnienie poziome na 1440/1024/820/768/390/320,
sekcje wyższe niż ekran, nierówne krawędzie .wrap, puste obrazy, cele dotyku, fokus pod sticky nagłówkiem."""
import functools, http.server, re, sys, threading
from pathlib import Path

root = Path(sys.argv[1])
BROWSER = "--bez-przegladarki" not in sys.argv
ERR, WARN = [], []
def err(m): ERR.append(m)
def warn(m): WARN.append(m)

css = "\n".join(p.read_text(errors="ignore") for p in root.rglob("*.css"))
pages = sorted(root.glob("*.html"))
# CSS wbudowany w <style> (starter v3 nie ma osobnych plików .css): bierzemy go ze wszystkich stron
inline_css = "\n".join(m for f in pages for m in re.findall(r"<style[^>]*>(.*?)</style>", f.read_text(errors="ignore"), flags=re.S))
css = css + "\n" + inline_css

# ---------- STATYCZNE: CSS ----------
if re.search(r"transition\s*:\s*all\b", css): err("CSS: `transition: all`, wypisz właściwości (tylko transform/opacity/kolory)")
for m in re.finditer(r"outline\s*:\s*(none|0)\b", css):
    ctx = css[max(0, m.start()-120):m.start()]
    if ":focus-visible" not in ctx and ":focus:not" not in ctx:
        err("CSS: `outline:none` bez zamiennika w :focus-visible"); break
if "scroll-margin" not in css: warn("CSS: brak `scroll-margin-top` na kotwicach/nagłówkach (fokus i #kotwice chowają się pod sticky nagłówkiem, WCAG 2.4.11)")
if "touch-action" not in css: warn("CSS: brak `touch-action: manipulation` na linkach i przyciskach (opóźnienie dotyku na części telefonów)")
if "color-scheme" not in css: warn("CSS: brak `color-scheme: light` w :root (natywne kontrolki i pasek przewijania)")

# ---------- STATYCZNE: HTML ----------
SIEROTKA = re.compile(r"(?<![\w\-/&;])([aAiIoOuUwWzZ]) (?=[^\s<])")
for f in pages:
    h = f.read_text(errors="ignore")
    body = re.sub(r"<(script|style|svg|template)\b.*?</\1>", "", h, flags=re.S)
    body = re.sub(r"<[^>]+>", lambda m: " " if m.group(0).startswith("</") else m.group(0), body)
    text = re.sub(r"<[^>]+>", "\x00", body)  # krawędzie tagów jako separator
    chunks = [c for c in text.split("\x00") if c.strip()]
    sier = [c.strip()[:60] for c in chunks if SIEROTKA.search(c)]
    if sier: warn(f"{f.name}: {len(sier)} tekstów z jednoliterowym spójnikiem bez twardej spacji (np. „{sier[0]}”): użyj `&nbsp;` po i, a, o, u, w, z")
    if re.search(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]\.\.\.(?!\.)", "\n".join(chunks)): warn(f"{f.name}: „...” w tekście, użyj „…”")
    if re.search(r"user-scalable\s*=\s*no|maximum-scale\s*=\s*1(\.0)?\b", h): err(f"{f.name}: viewport blokuje powiększanie (user-scalable=no / maximum-scale=1)")
    if re.search(r"<(div|span)\b[^>]*\bonclick\s*=", h): err(f"{f.name}: <div|span onclick>, użyj <button> albo <a>")
    if re.search(r"\bautofocus\b", h): warn(f"{f.name}: autofocus (przeskakuje fokus i czytnik ekranu)")
    for m in re.finditer(r"<(a|button)\b([^>]*)>(.*?)</\1>", h, flags=re.S):
        attrs, inner = m.group(2), m.group(3)
        if "aria-label" in attrs or "aria-labelledby" in attrs: continue
        if re.sub(r"<[^>]+>|\s|&nbsp;", "", re.sub(r"<svg\b.*?</svg>", "", inner, flags=re.S)) == "" and "<svg" in inner and "sr-only" not in inner:
            err(f"{f.name}: {m.group(1)} z samą ikoną i bez aria-label: {attrs.strip()[:60]}")
    if "color-scheme" not in h and "color-scheme" not in css: pass
    if re.search(r"<video\b", h) is None and re.search(r"\.gif\b", h): warn(f"{f.name}: animowany GIF, użyj <video muted loop playsinline> (lżejszy)")

# ---------- PRZEGLĄDARKA ----------
if BROWSER and pages:
    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        warn("Playwright niedostępny, pominięto kontrole w przeglądarce")
        BROWSER = False
if BROWSER and pages:
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(root)))
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    JS = """() => {
      const out = {over: document.documentElement.scrollWidth - innerWidth, tall: [], edges: [], empty: [], small: [], hidden: []};
      const vh = innerHeight;
      document.querySelectorAll('main > section, main section').forEach(s => {
        if (s.parentElement.closest('section')) return;
        const r = s.getBoundingClientRect(); if (r.height > vh * 1.15 && innerWidth >= 1200) out.tall.push([s.id || s.className.toString().slice(0, 30), Math.round(r.height)]);
      });
      document.querySelectorAll('[class~="wrap"]').forEach(w => {
        const cs = getComputedStyle(w); if (cs.display === 'none') return;
        const r = w.getBoundingClientRect(); const l = r.left, rr = innerWidth - r.right;
        if (r.width > 0 && Math.abs(l - rr) > 6 && r.width < innerWidth - 2) out.edges.push([w.className.toString().slice(0, 30), Math.round(l), Math.round(rr)]);
      });
      document.querySelectorAll('img').forEach(i => { const r = i.getBoundingClientRect(); if (r.width > 20 && i.complete && i.naturalWidth === 0) out.empty.push(i.getAttribute('src')); });
      if (innerWidth <= 480) document.querySelectorAll('a[href], button').forEach(e => {
        const r = e.getBoundingClientRect(); if (!r.width || getComputedStyle(e).display === 'inline') return;
        if (e.closest('p, li > a:only-child') && getComputedStyle(e).display === 'inline') return;
        if ((r.width < 24 || r.height < 24)) out.small.push([(e.textContent || e.getAttribute('aria-label') || e.className).trim().slice(0, 24), Math.round(r.width), Math.round(r.height)]);
      });
      return out;
    }"""
    FOCUS = """async () => {
      const head = document.querySelector('header'); const bad = [];
      const sticky = head && ['sticky', 'fixed'].includes(getComputedStyle(head).position);
      if (!sticky) return bad;
      const hb = head.getBoundingClientRect().bottom;
      const els = [...document.querySelectorAll('main a[href], main button, main summary')].slice(0, 60);
      for (const e of els) { e.focus({preventScroll: false}); await new Promise(r => setTimeout(r, 30));
        const r = e.getBoundingClientRect(); if (r.top < hb - 1 && r.bottom > 0) bad.push((e.textContent || e.getAttribute('aria-label') || '').trim().slice(0, 30)); }
      return bad;
    }"""
    with sync_playwright() as p:
        b = p.chromium.launch()
        for f in pages:
            if f.name == "404.html": continue
            for w, h in ((1440, 900), (1024, 768), (820, 1180), (768, 1024), (390, 844), (320, 640)):
                pg = b.new_page(viewport={"width": w, "height": h})
                pg.goto(f"http://127.0.0.1:{port}/{f.name}", wait_until="networkidle")
                pg.evaluate("document.querySelectorAll('[data-reveal]').forEach(e=>e.classList.add('is-visible'))")
                pg.wait_for_timeout(500)
                o = pg.evaluate(JS)
                tag = f"{f.name} @{w}"
                if o["over"] > 1: err(f"{tag}: przewija się poziomo (+{o['over']} px)")
                if o["tall"]: warn(f"{tag}: sekcje wyższe niż ekran: " + ", ".join(f"{n} {hh}px" for n, hh in o["tall"][:4]))
                if o["edges"]: warn(f"{tag}: nierówne krawędzie lewa/prawa: " + ", ".join(f"{n} {l}/{r}" for n, l, r in o["edges"][:3]))
                if o["empty"]: err(f"{tag}: obrazy bez treści (naturalWidth 0): {o['empty'][:3]}")
                if o["small"]: warn(f"{tag}: cele dotyku poniżej 24 px: " + ", ".join(f"{n} {a}x{c}" for n, a, c in o["small"][:4]))
                if w == 1440:
                    fb = pg.evaluate(FOCUS)
                    if fb: err(f"{tag}: fokus chowa się pod sticky nagłówkiem (brak scroll-margin-top): {fb[:3]}")
                pg.close()
        b.close()
    srv.shutdown()

for m in WARN: print("  UWAGA", m)
for m in ERR: print("  BŁĄD ", m)
print(f"\nStrony: {len(pages)} | błędy: {len(ERR)} | uwagi: {len(WARN)}")
sys.exit(1 if ERR else 0)
