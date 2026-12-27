#!/usr/bin/env python3
"""Buduje wtyczkę mateo-wlacznik (CSS, JS, fonty, zdjęcia, ikony, ZIP) i szablony JSON.
Źródła: projekt/strona.json, src/index.html, baza/, kierunki/, projekt/sekcje/, zrodla/.
Użycie (z dowolnego katalogu): python3 elementor/buduj.py"""
import gzip, hashlib, json, re, shutil, zipfile
from pathlib import Path

E = Path(__file__).resolve().parent
R = E.parent
W = E / "mateo-wlacznik"
S = json.loads((R / "projekt/strona.json").read_text())
HTML = (R / "src/index.html").read_text()
STRONY_HTML = "https://odprojektudorealizacji.pl/"   # /strony-html/ nie ma jeszcze w WordPressie
SEKCJE = ["wl-hero"]                                   # etap 3 dopisuje tu kolejne
IMG_URL = "https://mateoreklama.pl/wp-content/plugins/mateo-wlacznik/img/"

# ---------- CSS ----------
RANGI = ["tokens", "reset", "base", "layout", "components", "sections", "utilities"]

def bloki(css):
    """Dzieli CSS na (nagłówek, treść|None) z poszanowaniem nawiasów i cudzysłowów."""
    i = start = 0
    n = len(css)
    q = None
    while i < n:
        c = css[i]
        if q:
            if c == "\\": i += 1
            elif c == q: q = None
        elif c in "\"'": q = c
        elif c == ";":
            yield css[start:i].strip(), None
            start = i + 1
        elif c == "{":
            head = css[start:i].strip()
            d, j, qq = 1, i + 1, None
            while d:
                x = css[j]
                if qq:
                    if x == qq: qq = None
                elif x in "\"'": qq = x
                elif x == "{": d += 1
                elif x == "}": d -= 1
                j += 1
            yield head, css[i + 1:j - 1]
            i = j - 1
            start = j
        i += 1

def plaskie(css, ranga, kontekst, out):
    for head, body in bloki(css):
        if body is None:
            continue
        if head.startswith("@layer"):
            plaskie(body, RANGI.index(head.split()[1]), kontekst, out)
        elif head.startswith(("@media", "@supports")):
            plaskie(body, ranga, kontekst + (head,), out)
        else:
            out.append((ranga, kontekst, head, body.strip()))

def lista(sel):
    d, cur, out = 0, "", []
    for c in sel:
        d += c in "([" ; d -= c in ")]"
        if c == "," and not d:
            out.append(cur.strip()); cur = ""
        else:
            cur += c
    return out + [cur.strip()]

# klasy i id obecne w przenoszonych fragmentach oryginału + stany dodawane przez JS
def fragment(tag, start):
    a = HTML.index(start)
    return HTML[a:HTML.index("</%s>" % tag, a)]

czesci = [fragment("header", '<header class="site-header'), fragment("footer", '<footer class="stopka'),
          fragment("section", '<section class="hero')]
KLASY = {"js", "wl", "mn-open", "klik", "on", "jasna", "skip-link"}
IDY = {"hero", "nav", "mn-uslugi"}
for f in czesci:
    for m in re.findall(r'class="([^"]*)"', f): KLASY.update(m.split())
    IDY.update(re.findall(r' id="([^"]*)"', f))

def uzyty(sel):
    if "ton-" in sel: return False
    s = re.sub(r":(not|has)\([^()]*\)", "", sel)
    s = re.sub(r"\[[^\]]*\]", "", s)
    return all(k in KLASY for k in re.findall(r"\.([A-Za-z_][\w-]*)", s)) and all(i in IDY for i in re.findall(r"#([A-Za-z_][\w-]*)", s))

def przepisz(sel):
    """Selektor oryginału -> selektor w WordPressie (markup Elementora + prefiks body.wl)."""
    s = sel.replace(".tx>p", ".tx .hero-lead.elementor-widget.elementor-widget")   # Elementor: max-width o specyficzności (0,4,0)
    # bez Pro kontener nie dostanie atrybutu data-s: szyld to stan domyślny, także przed uruchomieniem JS
    s = s.replace("[data-s=szyld]", ":not([data-s=www])")
    # Elementor ma przy linku w nagłówku regułę o specyficzności (0,3,1)
    s = s.replace(".szyld a", ".szyld .elementor-heading-title>a")
    s = re.sub(r"\.b(?![\w-])", ".b .elementor-button", s)
    s = re.sub(r"(?<![\w.#-])(h[123])(?![\w-])", r"\1:is(*,.elementor-heading-title)", s)
    if s == ":root" or s == "body": return "body.wl"
    if s == "html": return "html:has(body.wl)"
    m = re.match(r"^(html[^\s]*|\.js)\s+(.*)$", s)
    if m: return "%s body.wl %s" % (m.group(1), m.group(2))
    if s.startswith("html"): return s + ":has(body.wl)"
    return "body.wl " + s

def css_wtyczki():
    reguly = []
    for p in [R / "baza/baza.css", R / "baza/ruch.css", R / "baza/efekty.css", R / ("kierunki/%s.css" % S["kierunek"])]:
        plaskie(re.sub(r"/\*.*?\*/", "", p.read_text(), flags=re.S), len(RANGI), (), reguly)
    for t in SEKCJE:
        plaskie(re.sub(r"/\*.*?\*/", "", (R / ("projekt/sekcje/%s.css" % t)).read_text(), flags=re.S), RANGI.index("sections"), (), reguly)
    reguly.sort(key=lambda r: r[0])   # sortowanie stabilne: kolejność warstw zostaje
    wynik, klatki, fonty = [], [], []
    for _, ktx, head, body in reguly:
        body = re.sub(r"\s+", " ", body)
        if head == "@font-face":
            if "Bebas" in body or "Arc" in body or "Fam" in body:
                fonty.append("@font-face{%s}" % body.replace("/assets/fonts/", "../fonty/"))
            continue
        if head.startswith("@keyframes"):
            klatki.append((head.split()[1], head, body)); continue
        if head.startswith("@"): continue
        sel = [przepisz(x) for x in lista(re.sub(r"\s+", " ", head)) if uzyty(x)]
        if not sel: continue
        r = "%s{%s}" % (",".join(sel), body)
        for k in reversed(ktx): r = "%s{%s}" % (k, r)
        wynik.append(r)
    tekst = "\n".join(wynik)
    anim = [("%s{%s}" % (h, b)) for n, h, b in klatki if re.search(r"animation[^;}]*[\s:]%s[\s;}]" % re.escape(n), tekst + "}")]
    adapter = (E / "zrodla/adapter.css").read_text()
    out = "\n".join(fonty) + "\n" + adapter + "\n" + tekst + "\n" + "\n".join(anim) + "\n"
    (W / "css/wlacznik.css").write_text(out)
    return len(out.encode())

# ---------- JS, pliki ----------
def js_wtyczki():
    m = (R / "statyczne/main.js").read_text()
    a = m[m.index("  // Menu: na telefonie"):m.index("  // Delikatne pojawianie")]
    a = a.replace('const pod = () => document.querySelectorAll("main, footer");',
                  '// WordPress: wszystko poza blokiem, w którym siedzi nagłówek\n'
                  '    const pod = () => Array.from(document.querySelectorAll("[data-elementor-type], main, footer")).filter((el) => !el.contains(nav));')
    b = m[m.index("// Hero: szyld na zmianę"):m.index("// Formularze:")]
    (W / "js/wlacznik.js").write_text('/* MATEO Włącznik: menu, hero, realizacje (z statyczne/main.js; generuje elementor/buduj.py) */\n(() => {\n  "use strict";\n\n' + a.rstrip() + "\n})();\n\n" + b)

def pliki():
    for f in (R / "projekt/fonty").glob("*.woff2"): shutil.copy(f, W / "fonty" / f.name)
    hero = S["strony"]["index"]["sekcje"][0]
    wz = ["k-noc", "k-swiatlo"] + [x for s in hero["strony"] for x in s[:2]]
    obr = json.loads((R / "projekt/obrazy.json").read_text())
    for n in wz:
        for w in obr[n]["ws"]: shutil.copy(R / "src/assets/img" / ("%s-%d.webp" % (n, w)), W / "img")
    shutil.copy(R / "src/assets/img/k-noc-tlo-480.webp", W / "img")
    (W / "img/obrazy.json").write_text(json.dumps({n: obr[n] for n in wz}))
    ik = json.loads(gzip.decompress((R / "biblioteka/ikony/phosphor-fill.json.gz").read_bytes()))
    for n in ["browser", "code", "pen-nib", "printer", "storefront", "wrench", "phone", "facebook-logo", "instagram-logo",
              "tiktok-logo", "map-pin", "envelope-simple", "arrow-right", "pause", "play"]:
        (W / "ikony" / (n + ".svg")).write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="currentColor">%s</svg>' % ik[n])

# ---------- szablony ----------
licznik = [0]
def nid():
    licznik[0] += 1
    return hashlib.md5(("wl%d" % licznik[0]).encode()).hexdigest()[:8]

def kont(cls, el, tag="div", **st):
    return {"id": nid(), "elType": "container", "isInner": False, "elements": el,
            "settings": dict({"content_width": "full", "html_tag": tag, "css_classes": cls}, **st)}

def widget(typ, cls="", **st):
    if cls: st["_css_classes"] = cls
    return {"id": nid(), "elType": "widget", "widgetType": typ, "isInner": False, "elements": [], "settings": st}

def spojniki(t):   # jak nbsp_html() w silnik/lib.php: jednoliterowe słowa nie zostają na końcu wiersza
    # tylko tekst między znacznikami, nigdy wewnątrz nich (<a href ...>)
    cz = re.split(r"(<[^>]*>)", t)
    return "".join(c if c.startswith("<") else re.sub(r"(?<![\w\-/&;])([aiouwzAIOUWZ]) +(?=[^\s<])", "\\1\u00a0", c) for c in cz)

def h(tekst, tag, cls="", link=None):
    st = {"title": tekst, "header_size": tag}
    if link: st["link"] = {"url": link}
    return widget("heading", cls, **st)

def txt(html, cls=""): return widget("text-editor", cls, editor=spojniki(html))

def zapisz(plik, tytul, typ, el):
    def wewn(e, poz):
        if e["elType"] == "container": e["isInner"] = poz > 0
        for d in e["elements"]: wewn(d, poz + 1)
    for e in el: wewn(e, 0)
    (E / plik).write_text(json.dumps({"version": "0.4", "title": tytul, "type": typ, "content": el, "page_settings": []}, ensure_ascii=False, indent=1))

def szablony():
    licznik[0] = 0
    f = S["firma"]
    zapisz("naglowek.json", "Włącznik: nagłówek", "container", [kont("wl-nag", [widget("shortcode", shortcode="[wl_naglowek]")])])

    d = S["strony"]["index"]["sekcje"][0]
    tx = kont("tx", [
        h(spojniki(d["h1"]), "h1"),
        txt("<p>%s</p>" % d["lead"], "hero-lead"),
        kont("r", [widget("button", "b", text="Wyceń projekt", link={"url": "#kontakt"}), widget("shortcode", shortcode="[wl_hero_przelacznik]")]),
    ])
    hero = kont("hero", [tx, widget("shortcode", "wl-scena", shortcode="[wl_hero_scena]")], "section", _element_id="hero")
    zapisz("strona-glowna.json", "Włącznik: strona główna", "page", [hero])

    adres = ('<address><p class="ik-map-pin"><span>%s, <span class="nw">%s %s</span><br>Spotkania tylko po umówieniu telefonicznym.</span></p>'
             '<a class="ik-envelope-simple" href="mailto:%s">%s</a>' % (f["ulica"], f["kod"], f["miasto"], f["email"], f["email"])) + \
        "".join('<a class="ik-%s-logo" href="%s">%s</a>' % (n.lower(), u, n) for n, u in zip(["Facebook", "Instagram", "TikTok"], f["same_as"])) + "</address>"
    adresy = lambda s: STRONY_HTML if s == "/strony-html/" else s
    ul = lambda poz, nazwa: '<nav aria-label="%s"><ul>%s</ul></nav>' % (nazwa, "".join('<li><a href="%s">%s</a></li>' % (adresy(u), n) for n, u in poz))
    tel = f["telefon"].replace(" ", "\u00a0")
    stopka = kont("stopka", [
        kont("szyld", [h(tel, "div", "", "tel:" + f["telefon_tel"])]),
        kont("sto", [
            kont("sto-dane", [h("MATEOREKLAMA", "div", "marka", "/"), txt(adres, "sto-adres")]),
            txt(ul([(x["nazwa"], x["slug"]) for x in S["uslugi"]], "Usługi w stopce"), "sto-lista"),
            txt(ul(S["menu"] + [["FAQ", "/faq/"], ["Polityka prywatności", "/polityka-prywatnosci/"]], "Menu w stopce"), "sto-lista"),
            txt("<p>© 2009–2026 MATEOREKLAMA Mateusz Graczyk, NIP %s. Ceny na stronie są cenami netto.</p>" % f["nip"], "prawa"),
        ]),
    ], "footer")
    zapisz("stopka.json", "Włącznik: stopka", "container", [stopka])

def paczka():
    z = E / "mateo-wlacznik.zip"
    z.unlink(missing_ok=True)
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as a:
        for p in sorted(W.rglob("*")):
            if p.is_file(): a.write(p, p.relative_to(E))
    return z.stat().st_size

if __name__ == "__main__":
    pliki(); js_wtyczki(); n = css_wtyczki(); szablony()
    print("CSS %d B, ZIP %d kB" % (n, paczka() // 1024))
