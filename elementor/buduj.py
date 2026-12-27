#!/usr/bin/env python3
"""Buduje naglowek.json, strona-glowna.json, stopka.json i zdjecia/wl-logo.svg (plan v2: bez wtyczki).
Kolory i pismo tylko z globalnych „WŁ …” (kit.py). Poprawki rób tutaj, nie w JSON-ie.
Użycie: python3 elementor/buduj.py      (wymaga fontTools i brotli)"""
import json, re, sys, urllib.parse
from pathlib import Path
from bs4 import BeautifulSoup
sys.path.insert(0, str(Path(__file__).resolve().parent))
import panel, kit
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

E = Path(__file__).resolve().parent
R = E.parent
HTML = (R / "src/index.html").read_text()
DANE = json.loads((R / "projekt/strona.json").read_text())["strony"]["index"]["sekcje"][0]
FOTO = "https://mateoreklama.pl/wp-content/uploads/wl/"   # etap 4: podmiana na adresy z Biblioteki mediów
STRONY_HTML = "https://odprojektudorealizacji.pl/"
ZUPA = BeautifulSoup(HTML, "html.parser")

# ---------- SVG: napis na szyldzie i logo w krzywych ----------
def krzywe(pliki, tekst, rozmiar, osie, x, y, odstep=0.0, srodek=True):
    fonty = []
    for p in pliki:
        f = TTFont(R / "projekt/fonty" / p)
        if "fvar" in f:
            jest = {a.axisTag: a for a in f["fvar"].axes}
            f = instantiateVariableFont(f, {k: min(max(v, jest[k].minValue), jest[k].maxValue) for k, v in osie.items() if k in jest})
        fonty.append(f)
    znaki, szer = [], 0.0
    for c in tekst:
        f = next(f for f in fonty if ord(c) in f.getBestCmap())
        g = f.getBestCmap()[ord(c)]
        k = rozmiar / f["head"].unitsPerEm
        znaki.append((f, g, k, szer))
        szer += f["hmtx"][g][0] * k + odstep * rozmiar
    start = x - szer / 2 if srodek else x
    d = []
    for f, g, k, dx in znaki:
        gs = f.getGlyphSet()
        pen = SVGPathPen(gs, lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, start + dx, y)))
        d.append(pen.getCommands())
    return "".join(d), szer

ARCHIVO = ["archivo-latin-wdth.woff2", "archivo-latin-ext-wdth.woff2"]

def svg_szyld():
    n1, _ = krzywe(ARCHIVO, "WIDAĆ", 120, {"wght": 900, "wdth": 112}, 257, 178, -0.04)
    n2, _ = krzywe(ARCHIVO, "Twoją firmę", 45, {"wght": 700, "wdth": 125}, 257, 240)
    p = "M403 437L915 475 920 760 403 743Z"
    return ('<svg class="pan sw" viewBox="0 0 1600 1066" role="img" aria-label="Widać Twoją firmę"><defs>'
            '<radialGradient id="wl-g" cx=".5" cy=".5" r=".75"><stop offset="0" class="g1"/><stop offset=".55" class="g2"/><stop offset="1" class="g3"/></radialGradient>'
            '<filter id="wl-bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="38"/></filter></defs>'
            f'<path d="{p}" class="luna" filter="url(#wl-bl)"/><path d="{p}" fill="url(#wl-g)"/>'
            f'<g class="napis" transform="matrix(1 .054 0 1 403 437)"><path d="{n1}"/><path d="{n2}"/></g></svg>')

def logo():
    d, szer = krzywe(["bebas-latin-wght.woff2"], "MATEOREKLAMA", 100, {"wght": 400}, 0, 70, srodek=False)
    (E / "zdjecia/wl-logo.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{szer:.0f}" height="80" viewBox="0 0 {szer:.1f} 80" fill="#F4F2EB"><path d="{d}"/></svg>')
    return szer / 100          # szerokość w em

# ---------- ikony Phosphor z oryginału jako maski CSS ----------
def maska(fragment_przed):
    """Pierwsze <svg> po podanym fragmencie HTML -> url(data:...) do mask."""
    a = HTML.index(fragment_przed)
    svg = HTML[HTML.index("<svg", a):HTML.index("</svg>", HTML.index("<svg", a)) + 6]
    d = re.search(r' d="([^"]+)"', svg).group(1)
    s = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 256 256'><path d='{d}'/></svg>"
    return 'url("data:image/svg+xml,%s")' % urllib.parse.quote(s)

def maska_stopki(fragment):
    stopka = HTML[HTML.index('<footer class="stopka"'):]
    return maska(stopka[stopka.index(fragment):][:80])

# ---------- klocki Elementora ----------
licznik = [0]
def nid():
    licznik[0] += 1
    return "1%07x" % (licznik[0] * 7919)

def kolor(x): return "globals/colors?id=wl" + x
def pismo(x): return "globals/typography?id=wl" + x

def wym(t, r=None, b=None, l=None, u="px"):
    r = t if r is None else r; b = t if b is None else b; l = r if l is None else l
    return {"unit": u, "top": str(t), "right": str(r), "bottom": str(b), "left": str(l), "isLinked": t == r == b == l}

def odst(v=0): return {"unit": "px", "column": str(v), "row": str(v), "isLinked": True, "size": v}

def kontener(dzieci, klasa="", glob=None, tytul="", **s):
    u = {"content_width": "full", "padding": wym(0), "flex_gap": odst(0), "flex_direction": "column"}
    if klasa: u["css_classes"] = klasa
    if tytul: u["_title"] = tytul
    if glob: u["__globals__"] = glob
    u.update(s)
    return {"id": nid(), "elType": "container", "isInner": False, "settings": u, "elements": dzieci}

def widget(typ, klasa="", glob=None, elements=None, **s):
    if klasa: s["_css_classes"] = klasa
    if glob: s["__globals__"] = glob
    return {"id": nid(), "elType": "widget", "widgetType": typ, "isInner": False, "settings": s, "elements": elements or []}

def naglowek_tekst(tekst, tag, kol, pis, klasa="", url=None):
    s = {"title": tekst, "header_size": tag}
    if url: s["link"] = {"url": url, "is_external": "", "nofollow": ""}
    return widget("heading", klasa, {"title_color": kolor(kol), "typography_typography": pismo(pis)}, **s)

def tekst(html, kol, pis, klasa=""):
    return widget("text-editor", klasa, {"text_color": kolor(kol), "typography_typography": pismo(pis)}, editor=html)

def zdjecie(plik, alt, klasa, url=None):
    s = {"image": {"url": FOTO + plik, "id": "", "alt": alt, "source": "library"}, "image_size": "full",
         "image_border_radius": wym(0)}
    if url: s.update(link_to="custom", link={"url": url})
    return widget("image", klasa, **s)

def lista(pozycje, kol, klasa, **s):
    ikony = [{"_id": nid()[1:], "text": t, "link": {"url": u}, "selected_icon": {"value": "", "library": ""}} for t, u in pozycje]
    return widget("icon-list", klasa, {"text_color": kolor(kol), "icon_typography_typography": pismo("tekst"),
                                       "text_color_hover": kolor("zolty")}, icon_list=ikony, **s)

def poza_edytorem(css):
    return css.replace("EDIT ", "body:not(.elementor-editor-active) ")

ZMIENNE = ("--z:var(--e-global-color-wlzolty);--noc:var(--e-global-color-wlnoc);--sciana:var(--e-global-color-wlsciana);"
           "--panel:var(--e-global-color-wlpanel);--jasny:var(--e-global-color-wlbialy);--cichy:var(--e-global-color-wlcichyc);"
           "--linia:var(--e-global-color-wlliniac);--ciemny:var(--e-global-color-wlczarny);--papier:var(--e-global-color-wlpanelj);"
           "--tusz:var(--e-global-color-wltusz);--linia-j:var(--e-global-color-wlliniaj);--bok:clamp(1.25rem,4vw,4rem)")

# ---------- hero ----------
HERO_CSS = """selector{ZMIENNE;--przel:var(--panel);position:relative;height:100svh;min-height:40rem;overflow:clip;display:block;color:var(--jasny)}
selector .wl-noc{position:absolute;top:50%;left:0;width:max(124vw,162svh);aspect-ratio:1600/1066;translate:-18.5% -47%;display:block}
selector .wl-noc>.elementor-element{position:absolute;inset:0;width:100%;height:100%;max-width:none}
selector .wl-noc .elementor-widget-container,selector .wl-noc a{width:100%;height:100%}
selector .wl-noc img{width:100%;height:100%;max-width:none;display:block;filter:saturate(.3)}
selector .wl-tlo img{filter:none;opacity:0;transition:opacity .6s}
selector[data-s=www] .wl-tlo img{opacity:1}
selector[data-s=www] .sw.sw.sw{opacity:0;animation:none}
selector .wl-pasek .elementor-widget{flex:1 1 auto;width:100%}
selector .pan{position:absolute;inset:0;width:100%;height:100%;overflow:visible;display:block}
selector .g1{stop-color:color-mix(in oklab,var(--z) 30%,white);stop-color:oklch(from var(--z) calc(l + .092) calc(c*.485) calc(h + 9))}
selector .g2{stop-color:var(--z)}
selector .g3{stop-color:color-mix(in oklab,var(--z) 86%,black);stop-color:oklch(from var(--z) calc(l - .088) c calc(h - 8))}
selector .luna{fill:color-mix(in oklab,var(--z) 94%,black);fill:oklch(from var(--z) calc(l - .038) calc(c*1.03) calc(h - 6));opacity:.75}
selector .napis{fill:var(--ciemny)}
selector .wl-cie{position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,transparent 46%,color-mix(in oklab,var(--noc) 85%,transparent) 72%),linear-gradient(0deg,var(--noc) 0,transparent 18%);width:auto;min-height:0}
selector .wl-tx{position:absolute;z-index:3;right:var(--bok);bottom:clamp(3rem,9vh,6rem);width:42%;display:block}
selector .wl-tx h1{margin:0;line-height:1;text-wrap:balance}
selector .wl-lead.elementor-widget.elementor-widget{margin:1.4rem 0 2rem;max-width:40ch}
selector .wl-lead p{margin:0;text-wrap:pretty}
selector .wl-rz.wl-rz,selector .wl-wybor.wl-wybor{position:static;--position:static}
selector .wl-rz{flex-direction:row;gap:2rem;align-items:center;flex-wrap:wrap}
selector .wl-rz>.elementor-element{width:auto;max-width:none;flex:0 0 auto}
selector .wl-b .elementor-button{display:inline-flex;align-items:center;justify-content:center;min-height:3.5rem;transition:box-shadow .35s}
selector .wl-b .elementor-button:hover,selector .wl-b .elementor-button:focus-visible{box-shadow:0 0 0 .3rem color-mix(in oklab,var(--z) 30%,transparent),0 0 3rem color-mix(in oklab,var(--z) 70%,transparent)}
selector .px{display:flex;align-items:center;gap:.6rem;font-family:"WL Familjen",sans-serif;font-size:1.0625rem}
selector .px[hidden]{display:none}
selector .px-s{display:inline-flex;padding:.3rem;border-radius:99px;background:var(--przel)}
selector .px button{border:0;margin:0;color:var(--jasny);font:inherit;font-weight:700;line-height:1.6;cursor:pointer;white-space:nowrap}
selector .px-s button{min-height:2.75rem;padding:.5rem 1.1rem;border-radius:99px;background:none}
selector .px-s button[aria-pressed=true]{background:var(--jasny);color:var(--ciemny)}
selector .px .px-z{display:grid;place-items:center;width:2.75rem;height:2.75rem;padding:0;flex:none;border-radius:50%;background:var(--przel)}
selector .px-z svg{width:1rem;height:1rem;fill:currentColor}
selector .px-z .i-graj,selector .px-z[data-pauza] .i-pauza{display:none}
selector .px-z[data-pauza] .i-graj{display:block}
selector .wl-sp{position:absolute;z-index:1;left:var(--bok);bottom:clamp(2.75rem,9vh,6rem);width:min(47vw,80svh);display:grid}
EDIT selector .wl-sp{visibility:hidden;opacity:0;translate:0 1rem;transition:opacity .6s,translate .6s,visibility 0s .6s}
selector[data-s=www] .wl-sp.wl-sp{visibility:visible;opacity:1;translate:0;transition:opacity .6s,translate .6s}
selector .wl-sp>.e-con{grid-area:1/1;position:relative;width:100%}
EDIT selector .wl-sp>.e-con{visibility:hidden}
selector .wl-sp>.e-con.on.on{visibility:inherit}
EDIT selector .wl-sp.wl-sp>.e-con:not(.on):not(.nast){display:none}
selector .wl-sp::before{content:"";position:absolute;z-index:-1;inset:-18% -14% -6%;width:auto;height:auto;border:0;pointer-events:none;background:radial-gradient(closest-side,color-mix(in oklab,var(--z) 26%,transparent),color-mix(in oklab,var(--z) 8%,transparent) 58%,transparent)}
selector[data-s=www] .wl-sp::before{animation:wl-swit 1.2s ease both}
selector .wl-okno{display:block;overflow:hidden;border-radius:1rem;background:color-mix(in oklab,var(--jasny) 96%,var(--noc) 1%);box-shadow:0 1.5rem 3.5rem -.5rem color-mix(in srgb,black 75%,transparent),0 0 0 1px color-mix(in oklab,var(--z) 35%,transparent)}
selector .wl-pasek.wl-pasek{justify-content:center}
selector .wl-pasek{height:2.1rem;display:flex;align-items:center;padding:0 .9rem 0 4.65rem;position:relative}
selector .wl-pasek::before{content:"";position:absolute;left:.9rem;top:50%;width:.65rem;height:.65rem;margin-top:-.325rem;border-radius:50%;background:var(--linia-j);box-shadow:1.05rem 0 0 var(--linia-j),2.1rem 0 0 var(--linia-j)}
selector .wl-pasek .elementor-widget-container,selector .wl-pasek .elementor-heading-title{width:100%}
selector .wl-pasek .elementor-heading-title{margin:0;padding:0 .75rem;border-radius:99px;background:white;font-size:.75rem;font-weight:600;line-height:1.35rem}
selector .wl-desk img{display:block;width:100%;max-width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;object-position:top}
selector .wl-mob{position:absolute;right:5%;bottom:-1.75rem;width:25.5%;max-width:25.5%;aspect-ratio:6/13;overflow:hidden;background:var(--sciana);border:3px solid var(--sciana);border-radius:1.45rem;box-shadow:0 0 0 1px color-mix(in srgb,white 25%,transparent),0 1.6rem 3.2rem -.4rem color-mix(in srgb,black 80%,transparent)}
selector .wl-mob .elementor-widget-container{height:100%}
selector .wl-mob img{display:block;width:100%;height:100%;object-fit:cover;object-position:top;border-radius:1.25rem}
selector .wl-mob::after{content:"";position:absolute;left:50%;top:.55rem;width:.5rem;height:.5rem;translate:-50% 0;border-radius:50%;background:var(--sciana);box-shadow:0 0 0 1.5px color-mix(in srgb,white 20%,transparent)}
selector .wl-podpis{padding-top:1.1rem;min-height:4.6rem;max-width:65%}
selector .wl-podpis .elementor-heading-title{margin:0}
selector .wl-podpis a{display:inline-flex;align-items:center;gap:.5rem;min-height:2rem;color:var(--jasny)}
selector .wl-podpis a:hover{color:var(--z)}
selector .wl-podpis a::after{content:"";width:1.1rem;height:1.1rem;flex:none;background:currentColor;-webkit-mask:STRZALKA center/contain no-repeat;mask:STRZALKA center/contain no-repeat}
selector .wl-sp::after{content:"";position:absolute;z-index:-1;left:1.4%;right:1.4%;bottom:1.4%;height:1px;width:auto;border:0;background:linear-gradient(90deg,transparent,color-mix(in oklab,var(--z) 70%,transparent),transparent);box-shadow:0 0 2.5rem .5rem color-mix(in oklab,var(--z) 22%,transparent)}
@media(prefers-reduced-motion:no-preference){
EDIT selector .sw{opacity:0}
EDIT selector:not([data-s=www]) .sw{animation:wl-zapal 1.7s linear var(--od,.5s) forwards}
selector.klik{--od:0s}
selector .wl-sp>.e-con.on img{animation:wl-mig .5s linear .35s both}
}
@media(prefers-reduced-motion:reduce){selector .wl-sp,selector .wl-tlo img{transition:none}selector .px .px-z{display:none}}
@media(max-width:1024px){
selector .wl-noc{width:235vw;top:0;translate:-19% -9%}
selector .wl-cie{background:linear-gradient(0deg,var(--noc) 34%,transparent 66%)}
selector .wl-tx{width:auto;left:var(--bok);right:var(--bok);bottom:1.5rem}
selector .wl-lead.elementor-widget.elementor-widget{margin:.8rem 0 1.2rem}
selector .wl-rz{flex-wrap:nowrap;justify-content:space-between;gap:.5rem}
selector .wl-b .elementor-button{min-height:3.25rem;padding:.5rem .9rem;font-size:.9375rem;white-space:nowrap}
selector .px-s{padding:.25rem}
selector .px-s button{padding:.3rem .65rem;font-size:.875rem}
selector .px .px-z{position:absolute;right:0;top:-3.25rem;margin:0}
selector .wl-sp{left:50%;translate:-50% 1rem;bottom:auto;top:clamp(5.375rem,calc(50svh - 18.625rem),8.375rem);width:min(94vw,54svh,calc((100svh - 29rem)*1.2))}
selector[data-s=www] .wl-sp.wl-sp{translate:-50% 0}
selector .wl-okno{border-radius:.6rem}
selector .wl-pasek{height:1.4rem;padding:0 .5rem 0 2.85rem}
selector .wl-pasek::before{left:.5rem;width:.4rem;height:.4rem;margin-top:-.2rem;box-shadow:.65rem 0 0 var(--linia-j),1.3rem 0 0 var(--linia-j)}
selector .wl-pasek .elementor-heading-title{font-size:.625rem;line-height:.95rem}
selector .wl-mob{right:4%;bottom:-1.5rem;width:26%;max-width:26%;border-width:2px;border-radius:.9rem}
selector .wl-mob img{border-radius:.75rem}
selector .wl-mob::after{width:.3rem;height:.3rem;top:.35rem}
selector .wl-podpis{padding:.5rem 0 0 .5rem;min-height:3.4rem}
selector .wl-podpis .elementor-heading-title{font-size:.875rem;line-height:1.3}
}
@media(min-width:34rem) and (max-width:1024px) and (min-height:44rem){selector .wl-sp{top:clamp(5.375rem,calc(50svh - 20.625rem),8.375rem);width:min(90vw,62svh)}}
@media(min-width:34rem) and (max-width:1024px){selector .wl-rz{justify-content:flex-start;gap:.8rem}selector .px .px-z{position:static;margin:0}}
@media(max-width:1024px){selector .wl-tx{display:block}}
@media(max-width:23rem){
selector .wl-tx h1.elementor-heading-title{font-size:2.15rem}
selector .wl-rz{gap:.35rem}
selector .wl-b .elementor-button{padding:.5rem .65rem;font-size:.8125rem}
selector .px-s button{padding:.3rem .45rem;font-size:.75rem}
}
@media(max-width:1024px) and (max-height:44rem){
selector{min-height:43rem}
selector .wl-sp{width:min(86vw,19rem);top:5.375rem}
selector .wl-tx h1.elementor-heading-title{font-size:2.15rem}
selector .wl-lead.elementor-widget.elementor-widget{margin:.6rem 0 .9rem;font-size:1rem}
selector .wl-tx{bottom:1rem}
}
body.elementor-editor-active selector{overflow:visible;margin-bottom:24rem}
body.elementor-editor-active selector .wl-sp{position:absolute;top:100%;bottom:auto;left:0;right:0;width:auto;translate:none;grid-template-columns:repeat(3,minmax(0,1fr));gap:3rem;padding:3rem var(--bok);background:var(--noc)}
body.elementor-editor-active selector .wl-sp>.e-con{grid-area:auto}
@keyframes wl-zapal{0%,8%{opacity:0}9%,13%{opacity:.75}14%,30%{opacity:.05}31%,37%{opacity:.9}38%,46%{opacity:.15}47%,60%{opacity:.85}61%,64%{opacity:.5}65%,100%{opacity:1}}
@keyframes wl-swit{from{opacity:0}}
@keyframes wl-mig{0%{opacity:0}20%{opacity:.9}40%{opacity:.25}65%,100%{opacity:1}}"""

SKRYPT = """<div class="px" hidden><div class="px-s" role="group" aria-label="Co pokazać"><button type="button" data-p="szyld" aria-pressed="true">Na ulicy</button><button type="button" data-p="www" aria-pressed="false">W internecie</button></div><button class="px-z" type="button" aria-label="Zatrzymaj zmianę">IKONY</button></div>
<script>
(function(start){ if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start(); })(function(){
  var h = document.getElementById('hero');
  if (!h) return;
  var box = h.querySelector('.px'), strony = [].slice.call(h.querySelectorAll('.wl-sp > .e-con'));
  var wybor = [].slice.call(box.querySelectorAll('.px-s button')), pz = box.querySelector('.px-z');
  if (document.body.classList.contains('elementor-editor-active') || !strony.length) { box.hidden = false; return; }
  var redukcja = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var nr = -1, www = false, pauza = false, widac = true, fokus = false, zegar = 0;
  box.hidden = false;
  strony.forEach(function (s) { s.inert = true; });
  function doladuj(i) { strony[i % strony.length].classList.add('nast'); }
  function pokaz(n) {
    www = n !== null;
    if (www) { nr = n; doladuj(nr); doladuj(nr + 1); }
    strony.forEach(function (s, i) { if (www) s.classList.toggle('on', i === nr); s.inert = !www || i !== nr; });
    h.setAttribute('data-s', www ? 'www' : 'szyld');
    wybor.forEach(function (b) { b.setAttribute('aria-pressed', String((b.dataset.p === 'www') === www)); });
  }
  function nastepna() { return www ? null : (nr + 1) % strony.length; }
  function plan() {
    clearTimeout(zegar);
    if (redukcja || pauza || !widac || fokus || document.hidden) return;
    zegar = setTimeout(function () { h.classList.add('klik'); pokaz(nastepna()); plan(); }, www ? 5000 : 4000);
  }
  function ustawPauze(p) {
    pauza = p; pz.toggleAttribute('data-pauza', p);
    pz.setAttribute('aria-label', p ? 'Wznów zmianę' : 'Zatrzymaj zmianę');
    plan();
  }
  wybor.forEach(function (b) { b.addEventListener('click', function () {
    h.classList.add('klik');
    if ((b.dataset.p === 'www') !== www) pokaz(nastepna());
    ustawPauze(true);
  }); });
  pz.addEventListener('click', function () { ustawPauze(!pauza); });
  h.addEventListener('focusin', function (e) { fokus = e.target.matches(':focus-visible'); plan(); });
  h.addEventListener('focusout', function (e) { if (!h.contains(e.relatedTarget)) { fokus = false; plan(); } });
  document.addEventListener('visibilitychange', plan);
  new IntersectionObserver(function (en) { widac = en[0].isIntersecting; plan(); }, { threshold: 0.2 }).observe(h);
  function start() { doladuj(0); plan(); }
  if (document.readyState === 'complete') start(); else addEventListener('load', start, { once: true });
});
</script>"""

def hero():
    noc = kontener([
        zdjecie("wl-k-noc-1600.webp", "Kaseton reklamowy na ścianie kamienicy nocą", "wl-foto"),
        zdjecie("wl-k-noc-tlo-480.webp", "", "wl-tlo"),
        zdjecie("wl-k-swiatlo-1600.webp", "", "sw"),
        widget("html", "wl-napis", html=svg_szyld()),
    ], "wl-noc", tytul="Hero: szyld")
    ikony = ""
    for klasa, przed in (("i-pauza", '<svg class="ik i-pauza"'), ("i-graj", '<svg class="ik i-graj"')):
        a = HTML.index(przed); s = HTML[a:HTML.index("</svg>", a) + 6]
        ikony += s.replace('class="ik ', 'class="')
    tx = kontener([
        naglowek_tekst(DANE["h1"], "h1", "bialy", "h1"),
        tekst("<p>%s</p>" % ZUPA.select_one(".hero .tx>p").decode_contents(), "cichyc", "leadh", "wl-lead"),
        kontener([
            widget("button", "wl-b", {"background_color": kolor("zolty"), "button_text_color": kolor("czarny"), "typography_typography": pismo("przyc"),
                                     "hover_color": kolor("czarny"), "button_background_hover_color": kolor("zolty")},
                   text="Wyceń projekt", link={"url": "#kontakt"}, background_background="classic", button_background_hover_background="classic",
                   text_padding=wym(16, 29), border_radius=wym(999), border_border="none"),
            widget("html", "wl-wybor", html=SKRYPT.replace("IKONY", ikony)),
        ], "wl-rz", tytul="Hero: przycisk i przełącznik", flex_direction="row"),
    ], "wl-tx", tytul="Hero: teksty")
    strony = []
    for desk, mob, adres, podpis, link in DANE["strony"]:
        strony.append(kontener([
            kontener([
                kontener([naglowek_tekst(adres, "div", "cichyj", "maly")], "wl-pasek", tytul="Pasek adresu"),
                zdjecie(f"wl-{desk}-1200.webp", f"Strona {adres} na komputerze", "wl-desk"),
            ], "wl-okno", tytul="Okno przeglądarki"),
            zdjecie(f"wl-{mob}-480.webp", f"Strona {adres} na telefonie", "wl-mob"),
            naglowek_tekst(podpis, "p", "bialy", "przyc", "wl-podpis", url=link),
        ], "", tytul=f"Strona {len(strony)+1}: {podpis.split(',')[0]}"))
    css = HERO_CSS.replace("ZMIENNE", ZMIENNE).replace("STRZALKA", maska('class="sp-l"'))
    return kontener([noc, kontener([], "wl-cie", tytul="Hero: przyciemnienie"), tx, kontener(strony, "wl-sp", tytul="Hero: strony klientów")], "wl-hero", {"background_color": kolor("noc")}, tytul="Hero",
                    html_tag="section", _element_id="hero", css_id="hero", background_background="classic", custom_css=poza_edytorem(css))

# ---------- nagłówek ----------
USLUGI = [("Strony WordPress", "/tworzenie-stron-internetowych/", "Strony i sklepy, które sam zaktualizujesz.", "browser"),
          ("Strony HTML", STRONY_HTML, "Strona bez wtyczek i aktualizacji.", "code"),
          ("Projekty graficzne", "/projekty-graficzne-materialow-reklamowych/", "Logo, wizytówki, ulotki i menu.", "pen"),
          ("Druk reklam", "/druk-materialow-reklamowych/", "Od wizytówki po baner i folię na szybę.", "printer"),
          ("Szyldy i oklejanie", "/montaz-reklam-i-oklejanie/", "Kasetony, witryny i samochody.", "store"),
          ("Opieka WordPress", "/pakiety-obsluga-wordpress/", "Aktualizacje i zmiany w pakiecie.", "wrench")]
MENU = [("Oferta", "/oferta/"), ("Realizacje", "/realizacje/"), ("Cennik", "/cennik-projekty-graficzne/"), ("O nas", "/o-nas/"), ("Kontakt", "/kontakt/")]

NAG_CSS = """selector{ZMIENNE;position:absolute;z-index:40;top:0;left:0;right:0;width:100%;flex-direction:row;align-items:center;justify-content:space-between;flex-wrap:nowrap;color:var(--jasny)}
selector .wl-logo{width:auto;flex:0 0 auto;line-height:0}
selector .wl-logo img{width:LOGOrem;height:auto;max-width:none}
selector .wl-menu{width:auto;flex:0 1 auto}
selector .e-n-menu-heading .e-n-menu-title{background:none}
selector .e-n-menu-heading .e-n-menu-title-container{font-family:"WL Familjen",sans-serif;font-weight:600;font-size:1.0625rem;color:var(--jasny)}
selector .e-n-menu-heading .e-n-menu-title-text{color:inherit}
selector .e-n-menu-dropdown-icon{color:var(--jasny)}
selector .wl-usl .elementor-icon-box-wrapper{position:relative;display:flex;flex-direction:row;gap:.85rem;align-items:flex-start;text-align:left;padding:.8rem;border-radius:.8rem}
selector .wl-usl .elementor-icon-box-wrapper::before{content:"";flex:none;width:2.4rem;height:2.4rem;border-radius:.6rem;background:var(--tusz)}
selector .wl-usl .elementor-icon-box-wrapper::after{content:"";position:absolute;left:1.25rem;top:1.25rem;width:1.5rem;height:1.5rem;background:var(--z);-webkit-mask:var(--ik) center/contain no-repeat;mask:var(--ik) center/contain no-repeat}
selector .wl-usl .elementor-icon-box-wrapper:hover{background:var(--z)}
selector .wl-usl .elementor-icon-box-content{flex:1}
selector .wl-usl .elementor-icon-box-title,selector .wl-usl .elementor-icon-box-description{margin:0;text-align:left;line-height:1.3}
selector .wl-usl .elementor-icon-box-description{line-height:1.35;margin-top:.15rem}
IKONY
selector .wl-soc .elementor-icon-list-items{display:flex;flex-direction:row;gap:.25rem;margin:0;padding:0}
selector .wl-soc .elementor-icon-list-item{margin:0;padding:0}
selector .wl-soc .elementor-icon-list-item>a{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--tusz)}
selector .wl-soc .elementor-icon-list-item>a::before{content:"";width:1.4rem;height:1.4rem;background:var(--z);-webkit-mask:var(--ik) center/contain no-repeat;mask:var(--ik) center/contain no-repeat}
selector .wl-soc .elementor-icon-list-text{position:absolute;width:1px;height:1px;padding:0;overflow:hidden;clip-path:inset(50%)}
SOC
@media(min-width:1025px){
selector .e-n-menu-heading .e-n-menu-title-text{font-size:1.0625rem!important;font-weight:600!important}
selector .e-n-menu-heading{gap:clamp(1.25rem,2.5vw,2.25rem)}
selector .e-n-menu-heading .e-n-menu-title{padding:0}
selector .e-n-menu-heading .e-n-menu-title-container{padding:0;min-height:2.75rem;background:linear-gradient(currentColor,currentColor) 0 80%/0 2px no-repeat;transition:background-size .25s}
selector .e-n-menu-heading .e-n-menu-title-container:hover{background-size:100% 2px}
selector .e-n-menu-item:last-child .e-n-menu-dropdown-icon,selector .e-n-menu-item:last-child .e-n-menu-content{display:none}
selector .e-n-menu-content{padding-top:.6rem}
selector .e-n-menu-dropdown-icon{width:2.06rem;justify-content:center}
selector .wl-usl.wl-usl{left:0!important;margin:.6rem var(--bok) 0 auto}
selector .wl-usl .elementor-icon-box-title{display:block}
selector .wl-usl .elementor-icon-box-title,selector .wl-usl .elementor-icon-box-title a{line-height:1.25}
selector .wl-usl .elementor-icon-box-description{font-size:.875rem!important;font-weight:400!important}
selector .wl-usl.wl-usl{--display:grid;--width:min(40rem,90vw);grid-template-columns:1fr 1fr;gap:.25rem;padding:.6rem;border-radius:1.2rem;background:var(--e-global-color-wljasny);color:var(--tusz);box-shadow:0 1.5rem 3.5rem color-mix(in srgb,black 45%,transparent),0 0 0 2px var(--z)}
selector .wl-konto{display:none}
}
@media(max-width:1024px){
selector .e-n-menu-toggle{color:var(--jasny);width:2.75rem;height:2.75rem;padding:0;background:none}
selector .e-n-menu-toggle svg{width:1.5rem;height:1.5rem;fill:currentColor}
selector .e-n-menu-toggle[aria-expanded=true]+.e-n-menu-wrapper{position:fixed;inset:86px 0 0;width:auto;height:calc(100dvh - 86px);max-height:none;margin:0;padding:.5rem 1.25rem 1.1rem;background:var(--e-global-color-wljasny);color:var(--tusz);overflow-y:auto;overscroll-behavior:contain}
selector .e-n-menu-heading{flex-direction:column;align-items:stretch;gap:0;width:100%;height:auto;max-height:none;margin:0;padding:0;background:none;overflow:visible}
selector .e-n-menu-item{display:flex;flex-direction:column;align-items:stretch;width:100%;border-bottom:1px solid color-mix(in srgb,var(--tusz) 15%,transparent)}
selector .e-n-menu-heading .e-n-menu-title{width:100%;justify-content:flex-start;padding:0}
selector .e-n-menu-heading .e-n-menu-title-container{flex:1;justify-content:flex-start;padding:0;min-height:clamp(50px,7.4dvh,62px);font:800 1.55rem/1 "WL Archivo Expanded",sans-serif!important;letter-spacing:-.035em!important;color:var(--tusz)!important}
selector .e-n-menu-dropdown-icon{display:none}
selector .e-n-menu-heading .e-n-menu-title-text{font:800 1.55rem/1 "WL Archivo Expanded",sans-serif!important;letter-spacing:-.035em!important;color:var(--tusz)!important}
selector .e-n-menu-item:first-child>.e-n-menu-content,selector .e-n-menu-item:last-child>.e-n-menu-content{display:block;width:100%;height:auto;max-height:none;overflow:visible;position:static}
selector .wl-konto .wl-soc.wl-soc{width:100%}
selector .e-n-menu-toggle{margin-right:-.5rem}
selector .wl-usl.wl-usl,selector .wl-konto.wl-konto{position:static;width:100%;height:auto;max-height:none;background:none;overflow:visible;animation:none}
selector .wl-usl.wl-usl{display:flex;flex-direction:column;gap:0;padding:0 0 .6rem}
selector .wl-usl .elementor-icon-box-wrapper{align-items:center;gap:.8rem;min-height:clamp(44px,5.6dvh,48px);padding:0 .3rem}
selector .wl-usl .elementor-icon-box-wrapper::before{width:1.9rem;height:1.9rem;border-radius:.5rem}
selector .wl-usl .elementor-icon-box-wrapper::after{left:.55rem;top:50%;margin-top:-.7rem;width:1.4rem;height:1.4rem}
selector .wl-usl .elementor-icon-box-title,selector .wl-usl .elementor-icon-box-title a{font-size:1.1rem;font-weight:600}
selector .wl-usl .elementor-icon-box-description{display:none}
selector .wl-konto.wl-konto{display:flex;flex-direction:row;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:.75rem;padding:1rem 0 0}
selector .wl-konto>.elementor-element{width:auto;max-width:none}
selector .wl-tel a{display:inline-flex;align-items:center;gap:.5rem;min-height:50px;padding:0 min(.85rem,3.4vw);border-radius:9rem;background:var(--z);color:var(--ciemny);white-space:nowrap;font-size:1.0625rem;font-weight:700}
selector .wl-tel a::before{content:"";width:1.5em;height:1.5em;background:currentColor;-webkit-mask:TEL center/contain no-repeat;mask:TEL center/contain no-repeat}
}"""

def naglowek(logo_em):
    pozycje, pod = [], []
    for i, (n, u) in enumerate(MENU):
        pozycje.append({"_id": "wlm%04d" % i, "item_title": n, "item_link": {"url": u}, "item_dropdown_content": "yes" if i in (0, len(MENU) - 1) else ""})
        if i == len(MENU) - 1:
            soc = [("Facebook", "https://www.facebook.com/mateoreklama"), ("Instagram", "https://www.instagram.com/mateoreklama"),
                   ("TikTok", "https://www.tiktok.com/@mateoreklama")]
            pod.append(kontener([naglowek_tekst("+48 507 513 486", "div", "czarny", "przyc", "wl-tel", url="tel:+48507513486"),
                                 lista(soc, "tusz", "wl-soc")], "wl-konto", tytul="Menu na telefonie: telefon i ikony", flex_direction="row"))
            continue
        if i:
            pod.append(kontener([], "wl-pusty", tytul="Pusty (bez podmenu)"))
            continue
        karty = [widget("icon-box", "wl-u%d" % k, {"title_color": kolor("tusz"), "description_color": kolor("tusz"),
                                                  "title_typography_typography": pismo("przyc"), "description_typography_typography": pismo("maly")},
                        selected_icon={"value": "", "library": ""}, title_text=t, description_text=op, link={"url": url}, title_size="span")
                 for k, (t, url, op, _) in enumerate(USLUGI)]
        pod.append(kontener(karty, "wl-usl", tytul="Panel Oferta"))
    for p in pod:
        p["isInner"] = True
    przed = ['href="%s"><svg' % u for u in ("/tworzenie-stron-internetowych/", "/strony-html/", "/projekty-graficzne-materialow-reklamowych/",
                                           "/druk-materialow-reklamowych/", "/montaz-reklam-i-oklejanie/", "/pakiety-obsluga-wordpress/")]
    ik = "\n".join("selector .wl-u%d{--ik:%s}" % (k, maska(p)) for k, p in enumerate(przed))
    menu = widget("mega-menu", "wl-menu", {"title_typography_typography": pismo("maly"), "menu_item_title_text_color_normal": kolor("bialy"), "menu_item_title_text_color_hover": kolor("bialy"), "menu_item_title_text_color_active": kolor("bialy")},
                  elements=pod, menu_items=pozycje, content_width="fit_to_content", content_horizontal_position="right",
                  item_position_horizontal="end", breakpoint_selector="tablet", open_on="hover", menu_name="Menu główne")
    logo_w = zdjecie("wl-logo.svg", "MATEOREKLAMA", "wl-logo", url="/")
    css = NAG_CSS.replace("ZMIENNE", ZMIENNE).replace("LOGO", "%.3f" % (logo_em * 2.3)).replace("IKONY", ik).replace("TEL", maska('class="mn-tel"'))
    css = css.replace("SOC", "\n".join("selector .wl-soc .elementor-icon-list-item:nth-child(%d){--ik:%s}" % (k + 1, maska('aria-label="%s"><svg' % n)) for k, n in enumerate(["Facebook", "Instagram", "TikTok"])))
    p = wym("1.3rem", "clamp(1.25rem,4vw,4rem)", u="custom")
    return kontener([logo_w, menu], "wl-nag", {"background_color": kolor("noc")}, tytul="Nagłówek", html_tag="div", background_background="classic",
                    flex_direction="row", padding=p, min_height={"unit": "px", "size": 86}, custom_css=css)

# ---------- stopka ----------
FIRMA = [("Tworzenie stron internetowych", "/tworzenie-stron-internetowych/"), ("Strony HTML", STRONY_HTML),
         ("Projekty graficzne", "/projekty-graficzne-materialow-reklamowych/"), ("Druk reklamowy", "/druk-materialow-reklamowych/"),
         ("Montaż reklam i\u00a0oklejanie", "/montaz-reklam-i-oklejanie/"), ("Opieka nad WordPressem", "/pakiety-obsluga-wordpress/")]
STRONY_MENU = MENU + [("FAQ", "/faq/"), ("Polityka prywatności", "/polityka-prywatnosci/")]

STOPKA_CSS = """selector{ZMIENNE;overflow:clip;color:var(--jasny);min-height:0}
selector .wl-szyld{position:relative;-wsrodku:70rem;margin-bottom:3.5rem;padding-top:4rem}
selector .wl-szyld::before{content:"";display:block;position:absolute;inset:0 18% auto;width:auto;height:4rem;border-style:solid;border-color:var(--linia);border-width:0 .35rem;border-radius:0}
selector .wl-szyld .elementor-heading-title{margin:0}
selector .wl-szyld .elementor-heading-title>a{display:block;text-align:center;padding:clamp(1.6rem,5vw,3.5rem) 1rem;border-radius:1.2rem;background:var(--z);color:var(--ciemny);box-shadow:0 0 4rem color-mix(in oklab,var(--z) 45%,transparent);white-space:nowrap}
selector .wl-szyld .elementor-heading-title>a:hover,selector .wl-szyld .elementor-heading-title>a:focus-visible{color:var(--ciemny);box-shadow:0 0 6rem color-mix(in oklab,var(--z) 55%,transparent)}
selector .wl-sto{-wsrodku:82rem;display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:2rem;align-items:start}
selector .wl-sto>.elementor-element{width:auto;max-width:none;min-width:0}
selector .wl-dane .wl-logo{margin-bottom:1rem;text-align:left}
selector .wl-dane .wl-logo img{width:LOGOrem;height:auto;max-width:100%}
selector .wl-adres p{text-wrap:pretty;margin:0;max-width:62ch;position:relative;padding-left:2.225rem}
selector .wl-adres p::before{content:"";position:absolute;left:0;top:.1em;width:1.5em;height:1.5em;background:var(--z);-webkit-mask:var(--ik) center/contain no-repeat;mask:var(--ik) center/contain no-repeat}
selector .elementor-icon-list-items{margin:0;padding:0;list-style:none}
selector .elementor-icon-list-item{margin:0;padding:0}
selector .elementor-icon-list-item>a{box-sizing:border-box;display:inline-flex;align-items:center;gap:.6rem;min-height:2.25rem;line-height:1.3;padding-block:.375rem;width:auto}
selector .elementor-icon-list-text{padding:0;line-height:1.3}
selector .elementor-icon-list-item>a{color:var(--jasny)}
selector .elementor-icon-list-item>a:hover .elementor-icon-list-text{color:var(--z)}
selector .wl-nav .elementor-icon-list-items{display:grid;gap:.4rem;justify-items:start}
selector .wl-kontakt{margin-top:.15rem}
selector .wl-kontakt .elementor-icon-list-items{display:grid;gap:.15rem;justify-items:start}
selector .wl-kontakt a::before{content:"";flex:none;width:1.5em;height:1.5em;background:var(--z);-webkit-mask:var(--ik) center/contain no-repeat;mask:var(--ik) center/contain no-repeat}
IKONY
selector .wl-prawa{grid-column:1/-1;border-top:1px solid var(--linia);padding-top:1.2rem}
selector .wl-prawa p{margin:0}
selector .wl-prawa.elementor-widget.elementor-widget{font-weight:400}
@media(prefers-reduced-motion:no-preference){@supports(animation-timeline:view()){
EDIT selector .wl-szyld .elementor-heading-title>a{animation:wl-on linear both;animation-timeline:view();animation-range:entry 20% entry 100%}}}
@media(max-width:1024px){selector .wl-sto{grid-template-columns:1fr 1fr}selector .wl-dane{grid-column:1/-1}}
@keyframes wl-on{0%,30%{filter:saturate(.15) brightness(.45);box-shadow:none}45%{filter:none}52%{filter:saturate(.3) brightness(.6)}100%{filter:none}}"""

def stopka(logo_em):
    ik = ["selector .wl-adres{--ik:%s}" % maska("<address><p>"),
          "selector .wl-kontakt li:nth-child(1) a{--ik:%s}" % maska_stopki('href="mailto:')]
    for i, n in enumerate(("facebook", "instagram", "tiktok"), 2):
        stopka_html = HTML[HTML.index('<footer'):]
        a = stopka_html.index('href="https://www.%s.com/' % n)
        ik.append("selector .wl-kontakt li:nth-child(%d) a{--ik:%s}" % (i, maska(HTML[HTML.index('<footer') + a:][:60])))
    tel = naglowek_tekst("+48 507 513 486", "div", "czarny", "tel", url="tel:+48507513486")
    dane = kontener([
        zdjecie("wl-logo.svg", "MATEOREKLAMA", "wl-logo", url="/"),
        tekst('<p>Al. Tadeusza Kościuszki 101, <span style="white-space:nowrap">90-441 Łódź</span><br>Spotkania tylko po umówieniu telefonicznym.</p>', "bialy", "tekst", "wl-adres"),
        lista([("biuro@mateoreklama.pl", "mailto:biuro@mateoreklama.pl"), ("Facebook", "https://www.facebook.com/mateoreklama"),
               ("Instagram", "https://www.instagram.com/mateoreklama"), ("TikTok", "https://www.tiktok.com/@mateoreklama")], "bialy", "wl-kontakt"),
    ], "wl-dane", tytul="Stopka: dane")
    sto = kontener([
        dane,
        lista(FIRMA, "bialy", "wl-nav"),
        lista(STRONY_MENU, "bialy", "wl-nav"),
        tekst("<p>© 2009–2026 MATEOREKLAMA Mateusz Graczyk, NIP 7262505785. Ceny na stronie są cenami netto.</p>", "cichyc", "maly", "wl-prawa"),
    ], "wl-sto", tytul="Stopka: kolumny")
    css = STOPKA_CSS.replace("ZMIENNE", ZMIENNE).replace("LOGO", "%.3f" % (logo_em * 3)).replace("IKONY", "\n".join(ik))
    return kontener([kontener([tel], "wl-szyld", tytul="Stopka: szyld z telefonem"), sto], "wl-stopka", {"background_color": kolor("noc")}, tytul="Stopka", html_tag="div",
                    background_background="classic", padding=wym("2rem", "clamp(1.25rem,4vw,4rem)", "2.5rem", u="custom"),
                    custom_css=poza_edytorem(css))

KROJE = {'"WL Archivo Expanded"': "wlh2", '"WL Archivo"': "wlcytat", '"WL Familjen"': "wltekst"}
def do_panelu(k):
    """Kroje pisma w CSS z ustawień witryny, proste reguły układu do pól panelu."""
    if k["settings"].get("custom_css"):
        for n, i in KROJE.items():
            k["settings"]["custom_css"] = k["settings"]["custom_css"].replace(n, "var(--e-global-typography-%s-font-family)" % i)
        panel.przenies(k)
    else:
        for d in k["elements"]: do_panelu(d)

def zapisz(plik, tytul, typ, tresc):
    for k in tresc: do_panelu(k)
    (E / plik).write_text(json.dumps({"version": "0.4", "title": tytul, "type": typ, "page_settings": [], "content": tresc},
                                     ensure_ascii=False, indent=1))

if __name__ == "__main__":
    em = logo()
    zapisz("naglowek.json", "Włącznik: nagłówek", "header", [naglowek(em)])
    import sekcje
    tresc = [hero()] + sekcje.wszystkie(globals())
    for k in tresc: k["isInner"] = True
    main = kontener(tresc, "wl-main", tytul="Treść strony", html_tag="main", _element_id="content")
    zapisz("strona-glowna.json", "Włącznik: strona główna", "page", [main])
    zapisz("stopka.json", "Włącznik: stopka", "footer", [stopka(em)])
    kit.main(); print("CSS -> panel:", panel.licz)
    zle = [f for f in ("naglowek.json", "strona-glowna.json", "stopka.json") if re.search("#FFC937", (E / f).read_text(), re.I)]
    print("OK", {f.name: f.stat().st_size for f in E.glob("*.json")}, "#FFC937 w:", zle)
