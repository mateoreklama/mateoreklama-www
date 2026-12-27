"""9 sekcji strony głównej (etap 3). Wywoływane z buduj.py. Teksty brane z src/index.html (razem z twardymi spacjami),
CSS przepisany z projekt/sekcje/*.css na klasy elementów Elementora. Kolory tylko z globalnych."""
import re


def wszystkie(B):
    globals().update(B)
    return [uslugi(), realizacje(), opinie(), firma(), kroki(), opieka(), test_wp(), faq(), kontakt()]


# ---------- wspólne ----------
def g(x): return "var(--e-global-color-wl%s)" % x


CIEMNE = dict(noc="noc", sciana="sciana", panel="panel", **{"tekst-1": "bialy", "cichy": "cichyc", "c-line": "liniac"})
JASNE = dict(noc="jasny", sciana="jasny2", panel="panelj", **{"tekst-1": "tusz", "cichy": "cichyj", "c-line": "liniaj"})
BAZA = """selector *,selector *::before,selector *::after{box-sizing:border-box}
selector .elementor-widget{margin:0;max-width:100%}
selector .elementor-heading-title{margin:0;text-wrap:balance;overflow-wrap:break-word}
selector p{margin:0;max-width:62ch;text-wrap:pretty;line-height:1.6}
selector p+p{margin-top:1rem}
selector ul{margin:0}
selector .lk .elementor-heading-title>a{display:inline-flex;gap:.6rem;align-items:center;min-height:2.75rem;color:inherit}
selector .lk .elementor-heading-title>a::after{content:"";width:1.5em;height:1.5em;flex:none;background:currentColor;-webkit-mask:STRZALKA center/contain no-repeat;mask:STRZALKA center/contain no-repeat;transition:translate .25s}
selector .lk .elementor-heading-title>a:hover::after{translate:.4rem 0}
selector .bt .elementor-button{display:inline-flex;align-items:center;justify-content:center;min-height:3.5rem;transition:box-shadow .35s}
selector .bt .elementor-button:hover,selector .bt .elementor-button:focus-visible{box-shadow:0 0 0 .3rem color-mix(in oklab,var(--z) 30%,transparent),0 0 3rem color-mix(in oklab,var(--z) 70%,transparent)}
"""
BEZ = "width:auto;height:auto;border:0;"   # zerowanie ::before / ::after kontenera Elementora


def css_sekcji(css, jasna=False):
    v = JASNE if jasna else CIEMNE
    zm = ";".join("--%s:%s" % (k, g(x)) for k, x in v.items())
    zm += ";--z:%s;--ciemny:%s;--zgaszony:%s;--bok:clamp(1.25rem,4vw,4rem)" % (g("zolty"), g("czarny"), g("zgasz"))
    full = "selector{%s;color:var(--tekst-1)}\n" % zm + BAZA + css
    if jasna:
        kolko = "width:1.9rem;height:1.9rem;border-radius:50%;background:IKONA center/1.1rem no-repeat,var(--z);-webkit-mask:none;mask:none"
        full += "\nselector .lk .elementor-heading-title>a::after{" + kolko.replace("IKONA", maska('class="sp-l"')) + "}"
        full += "\nselector .tel.tel a::before{" + kolko.replace("IKONA", maska('class="mn-tel"')) + "}"
    return poza_edytorem(full.replace("STRZALKA", maska('class="sp-l"')).replace("BEZ;", BEZ))


def sekcja(dzieci, klasa, tytul, css, tlo, jasna=False, pad=("clamp(4.5rem,10vh,7.5rem)", "clamp(1.25rem,4vw,4rem)"), **s):
    p = wym(pad[0], pad[1], pad[2] if len(pad) > 2 else pad[0], u="custom")
    return kontener(dzieci, klasa, {"background_color": kolor(tlo)}, tytul=tytul, html_tag="section",
                    background_background="classic", padding=p, custom_css=css_sekcji(css, jasna), **s)


def t(sel): return ZUPA.select_one(sel).get_text().strip()
def wn(sel): return ZUPA.select_one(sel).decode_contents().strip()
def a(sel):
    e = ZUPA.select_one(sel)
    return e.get_text().strip(), url(e["href"])
def url(u): return STRONY_HTML if u == "/strony-html/" else u


def rozmiar(klasa, css):
    """Własny rozmiar nagłówka, mocniejszy od globalnego stylu pisma."""
    return "selector .%s.%s.%s .elementor-heading-title{%s}\n" % (klasa, klasa, klasa, css)


def link_lk(tekst_, u, kol, klasa="lk"):
    return naglowek_tekst(tekst_, "div", kol, "przyc", klasa, url=u)


def przycisk(tekst_, u):
    return widget("button", "bt", {"background_color": kolor("zolty"), "button_text_color": kolor("czarny"), "typography_typography": pismo("przyc"),
                                   "hover_color": kolor("czarny"), "button_background_hover_color": kolor("zolty")},
                  text=tekst_, link={"url": u}, background_background="classic", button_background_hover_background="classic",
                  text_padding=wym(16, 29), border_radius=wym(999), border_border="none")


def ikona_svg(nazwa, fragment):
    """Zapisuje ikonę z oryginału jako plik SVG i zwraca ustawienie widżetu."""
    (E / "zdjecia/ikony").mkdir(exist_ok=True)
    svg = re.search(r"<svg.*?</svg>", fragment, re.S).group(0)
    d = re.search(r' d="([^"]+)"', svg).group(1)
    (E / f"zdjecia/ikony/{nazwa}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="currentColor"><path d="{d}"/></svg>')
    return {"value": {"url": FOTO + f"ikony/{nazwa}.svg", "id": ""}, "library": "svg"}


# ---------- 1. usługi ----------
def uslugi():
    pozycje = []
    for li in ZUPA.select(".ul li"):
        gl = li.select_one("a")
        nazwa = gl.select_one("span").get_text()
        dzieci = [kontener([naglowek_tekst(nazwa, "span", "tusz", "usluga", "naz"),
                            tekst("<p>%s</p>" % gl.select_one("small").get_text(), "cichyj", "lead", "op")],
                           "ua", tytul=f"Usługa: {nazwa} (link)", html_tag="a", link={"url": url(gl["href"])})]
        x = li.select_one(".ul-xa")
        if x:
            dzieci.append(naglowek_tekst(x.get_text().strip(), "div", "cichyj", "przyc", "ux", url=url(x["href"])))
        pozycje.append(kontener(dzieci, "u", tytul=f"Usługa: {nazwa}"))
    css = rozmiar("h", "font-size:clamp(1.5rem,2.4vw,2.2rem);letter-spacing:-.02em") + """selector .h{margin-bottom:1.5rem}
selector .u{view-timeline:--l block}selector .u+.u{border-top:1px solid var(--c-line)}
selector .ua{display:grid;grid-template-columns:minmax(0,7.2fr) minmax(0,4.8fr) auto;align-items:center;gap:2rem;padding-block:.15rem;color:var(--tekst-1)}
selector .ua>.naz{justify-self:start;width:auto}
selector .ua>.naz .elementor-heading-title{display:block;padding-inline:.12em;margin-inline:-.12em;border-radius:.16em;text-wrap:wrap}
selector .ua>.op{max-width:24rem;line-height:1.45;text-wrap:balance}
selector .ua>.op p{line-height:1.45;text-wrap:balance}
selector .ua::after{content:"";display:block;position:static;grid-column:3;grid-row:1;width:3rem;height:3rem;border-radius:50%;border:2px solid var(--tekst-1);background:none;transition:translate .25s,background-color .25s}
selector .ua::before{content:"";display:block;position:static;grid-column:3;grid-row:1;justify-self:center;z-index:1;width:1.3rem;height:1.3rem;border:0;background:var(--tekst-1);-webkit-mask:STRZALKA center/contain no-repeat;mask:STRZALKA center/contain no-repeat;transition:translate .25s}
selector .ua:hover::after,selector .ua:focus-visible::after{translate:4px 0;background:var(--z);border-color:var(--z)}
selector .ua:hover::before,selector .ua:focus-visible::before{translate:4px 0;background:var(--ciemny)}
selector .ux{margin:0 0 .5rem}selector .ux a{display:inline-flex;align-items:center;gap:.4rem;min-height:2rem;color:var(--cichy)}selector .ux a:hover{color:var(--tekst-1)}
selector .ux a::after{content:"";width:1rem;height:1rem;background:currentColor;-webkit-mask:STRZALKA center/contain no-repeat;mask:STRZALKA center/contain no-repeat}
selector .ua:hover>.naz .elementor-heading-title,selector .ua:focus-visible>.naz .elementor-heading-title{background:var(--z);box-shadow:0 0 2.5rem color-mix(in oklab,var(--z) 75%,transparent)}
@supports(animation-timeline:view()){@media(prefers-reduced-motion:no-preference){
EDIT selector .ua>.naz .elementor-heading-title{animation:wl-swie linear both;animation-timeline:--l;animation-range:cover 18% cover 82%}
EDIT selector .ua:hover>.naz .elementor-heading-title{animation:none}}}
@keyframes wl-swie{0%,24%,33%,78%,100%{background-color:transparent;box-shadow:none}30%,37%,66%{background-color:var(--z);box-shadow:0 0 2.5rem color-mix(in oklab,var(--z) 75%,transparent)}}
@media(max-width:1024px){selector .u{padding-block:.7rem}selector .ua{grid-template-columns:minmax(0,1fr) auto;gap:.3rem 1rem}selector .ua>.naz{grid-column:1;grid-row:1}selector .ua>.op{grid-column:1;grid-row:2}selector .ua>.op p{font-size:1rem}selector .ua::after,selector .ua::before{grid-column:2;grid-row:1/3}selector .ua::after{width:2.6rem;height:2.6rem}}"""
    return sekcja([naglowek_tekst(t(".ul h2"), "h2", "tusz", "h2", "h"), kontener(pozycje, "lista", tytul="Usługi: lista")],
                  "wl-uslugi", "Usługi", css, "jasny", True, pad=("clamp(3rem,6vh,5rem)", "clamp(1.25rem,4vw,4rem)"))


# ---------- 2. realizacje ----------
def realizacje():
    karty = []
    for i, li in enumerate(ZUPA.select(".re-rzad li")):
        link = li.select_one("a"); img = li.select_one("img")
        pod = li.select_one(".pod"); male = pod.select_one("small").get_text()
        nazwa = pod.get_text()[:-len(male)]
        plik = "wl-" + img["src"].split("/")[-1]
        kl = "k o%d%s" % (i % 4, " foto" if "foto" in li.get("class", []) else "")
        karty.append(kontener([zdjecie(plik, img["alt"], "szyba"), naglowek_tekst(nazwa, "div", "bialy", "przyc", "pod"),
                               naglowek_tekst(male, "div", "cichyc", "maly", "male")],
                              kl, tytul=f"Realizacja: {nazwa}", html_tag="a", link={"url": link["href"]}))
    wsz = a(".re-wa")
    st = kontener([
        kontener([naglowek_tekst(t(".re h2"), "h2", "bialy", "h2", "h"), tekst("<p>%s</p>" % t(".re-gl p"), "cichyc", "tekst", "lid")], "gl", tytul="Realizacje: nagłówek"),
        kontener(karty, "rzad", tytul="Realizacje: rząd"),
        kontener([], "pas", tytul="Pasek postępu"),
        link_lk(wsz[0], wsz[1], "bialy", "wsz"),
    ], "st", tytul="Realizacje: przypięty ekran")
    css = """selector{view-timeline:--r block}
selector .st{padding:5rem 0;overflow:clip}
selector .gl{padding-inline:var(--bok);flex-direction:row;flex-wrap:wrap;gap:1rem 3rem;align-items:flex-end;justify-content:space-between;margin-bottom:2.5rem}
selector .gl>.elementor-element{width:auto}
selector .gl .h .elementor-heading-title{max-width:18ch}@media(max-width:340px){selector .gl .h{padding-right:2px}}selector .gl .lid{max-width:36ch}
selector .rzad{display:flex;flex-direction:row;flex-wrap:nowrap;gap:2rem;align-items:flex-end;overflow-x:auto;padding:2rem var(--bok);scroll-snap-type:x proximity;scroll-padding-inline:var(--bok)}
selector .k{flex:none;width:min(70vw,19rem);scroll-snap-align:start;gap:0;color:var(--tekst-1)}
selector .k.o1{width:min(62vw,15rem)}selector .k.o2{width:min(76vw,23rem)}selector .k.o3{width:min(66vw,17rem)}selector .k.foto{width:min(80vw,25rem)}
selector .szyba{height:min(48svh,27rem);overflow:clip;border-radius:.9rem;box-shadow:0 0 0 2px color-mix(in oklab,var(--zgaszony) 80%,var(--sciana)),0 0 3.5rem color-mix(in oklab,var(--tekst-1) 24%,transparent);transition:box-shadow .3s}
selector .o1 .szyba{height:min(40svh,22rem)}selector .o3 .szyba{height:min(44svh,24rem)}
selector .szyba .elementor-widget-container{height:100%}
selector .szyba img{display:block;width:100%;height:100%;max-width:100%;object-fit:cover;object-position:top;transition:object-position 3s linear}
selector .foto .szyba img{object-position:center}
selector .k:hover .szyba,selector .k:focus-visible .szyba{box-shadow:0 0 0 2px var(--z),0 0 4rem color-mix(in oklab,var(--z) 45%,transparent)}
selector .k:hover img{object-position:bottom}selector .k.foto:hover img{object-position:center}
selector .pod{margin-top:1rem}selector .pod .elementor-heading-title{line-height:1.6}selector .male .elementor-heading-title{line-height:1.6}
selector .pas{display:none;height:3px;min-height:0;margin:1.5rem var(--bok) 0;width:auto;background:var(--c-line);overflow:hidden}
selector .pas::after{content:"";display:block;position:static;BEZ;height:100%;width:100%;background:var(--z);box-shadow:0 0 1rem var(--z);transform-origin:left}
selector .wsz{margin:1.5rem var(--bok) 0;align-self:flex-start;width:auto}
selector .wsz a{display:inline-flex;align-items:center;gap:.6rem;min-height:3rem;padding:.6rem 1.6rem;border-radius:10rem;border:2px solid var(--tekst-1)}
selector .wsz a:hover{background:var(--tekst-1);color:var(--noc)}
selector .wsz a::after{content:"";width:1.5em;height:1.5em;background:currentColor;-webkit-mask:STRZALKA center/contain no-repeat;mask:STRZALKA center/contain no-repeat}
@media(max-width:1024px){selector .st{padding:3.5rem 0}selector .rzad{scroll-snap-type:x mandatory;gap:1rem}}
@supports(animation-timeline:view()){@media(prefers-reduced-motion:no-preference) and (min-width:1025px){
EDIT selector{height:240vh}EDIT selector .st{position:sticky;top:0;height:100svh;justify-content:center;padding:0}
EDIT selector .rzad{width:max-content;max-width:none;align-self:flex-start;overflow:visible;animation:wl-jedz linear both;animation-timeline:--r;animation-range:contain 4% contain 96%}
EDIT selector .pas{display:block}EDIT selector .pas::after{animation:wl-pas linear both;animation-timeline:--r;animation-range:contain 4% contain 96%}}}
@keyframes wl-pas{from{scale:.08 1}to{scale:1 1}}
@keyframes wl-jedz{to{translate:calc(-100% + 100vw) 0}}"""
    return sekcja([st], "wl-realizacje", "Realizacje", css, "sciana", pad=("0", "0"))


# ---------- 3. opinie ----------
def opinie():
    lk = a(".op .lk")
    lewa = kontener([naglowek_tekst(t(".op h2"), "h2", "czarny", "h2", "h"), tekst("<p>%s</p>" % t(".op .li p"), "czarny", "lead", "lid"),
                     link_lk(lk[0], lk[1], "czarny")], "li", tytul="Opinie: nagłówek")
    karty = []
    for i, f in enumerate(ZUPA.select(".op figure")):
        kto = f.select_one(".kto").get_text()
        gw = widget("rating", "gw", {"icon_color": kolor("zolty")}, rating_scale={"unit": "px", "size": 5}, rating_value=5,
                    icon_size={"unit": "rem", "size": 1.1}, icon_gap={"unit": "rem", "size": .2})
        karty.append(kontener([kontener([gw, tekst("<blockquote>%s</blockquote>" % f.select_one("blockquote").get_text(), "bialy", "przyc", "cyt"),
                                         tekst("<p>%s</p>" % kto, "cichyc", "tekst", "kto")], "karta", tytul="Karta opinii")],
                              "fig f%d" % i, tytul="Opinia: " + kto.split(",")[0]))
    css = rozmiar("h", "font-size:clamp(2.6rem,4.6vw,5.2rem);letter-spacing:-.05em") + """selector{overflow:clip}
selector::before{content:"";display:block;position:static;BEZ;height:1.1rem;background:var(--ciemny);margin-inline:calc(var(--bok)*-1)}
selector .tab{display:grid;grid-template-columns:1.3fr repeat(3,minmax(0,1fr));gap:2rem;align-items:start;view-timeline:--t block;max-width:90rem;margin:auto;width:100%}
selector .tab>.e-con{min-width:0;width:auto}
selector .li{padding-top:5rem;align-items:flex-start;color:var(--ciemny)}selector .li .lid{margin:1.4rem 0;max-width:28ch}
selector .fig{position:relative;transform-origin:50% 0;padding-top:6rem}selector .fig.f1{padding-top:11rem}selector .fig.f2{padding-top:8rem}
selector .fig::before{content:"";display:block;position:absolute;inset:0 18% auto;width:auto;height:6rem;border-style:solid;border-color:var(--ciemny);border-width:0 .35rem;background:none}
selector .fig.f1::before{height:11rem}selector .fig.f2::before{height:8rem}
selector .karta{background:var(--ciemny);color:var(--tekst-1);padding:1.6rem;border-radius:1.2rem;box-shadow:0 2rem 3rem color-mix(in oklab,var(--ciemny) 25%,transparent)}
selector .gw{margin-bottom:1rem}
selector .cyt blockquote{margin:0;padding:0;border:0;font:700 clamp(1.15rem,1.5vw,1.45rem)/1.3 "WL Archivo",sans-serif;font-style:normal;color:inherit;letter-spacing:-.02em}
selector .kto{margin-top:1.2rem}
@supports(animation-timeline:view()){@media(prefers-reduced-motion:no-preference){EDIT selector .fig{animation:wl-buja linear both;animation-timeline:--t;animation-range:entry 0 cover 70%}EDIT selector .fig.f1{animation-name:wl-buja2}}}
@keyframes wl-buja{0%{rotate:8deg}25%{rotate:-6deg}48%{rotate:4deg}68%{rotate:-2deg}85%{rotate:1deg}100%{rotate:0deg}}
@keyframes wl-buja2{0%{rotate:-7deg}25%{rotate:5deg}48%{rotate:-3deg}68%{rotate:2deg}85%{rotate:-1deg}100%{rotate:0deg}}
@media(max-width:1024px){selector .tab{grid-template-columns:minmax(0,1fr);gap:0}selector .li{padding-top:3.5rem}selector .fig.fig{padding-top:3rem}selector .fig.fig::before{height:3rem}}"""
    return sekcja([kontener([lewa] + karty, "tab", tytul="Opinie: tablice")], "wl-opinie", "Opinie", css, "zolty", pad=("0", "clamp(1.25rem,4vw,4rem)", "5rem"))


# ---------- 4. firma i ceny ----------
def firma():
    leady = ZUPA.select(".fi .lead")
    lk1, lk2 = a(".fi-g>div:first-child .lk"), a(".fi-c .lk")
    lewa = kontener([naglowek_tekst(t(".fi h2"), "h2", "tusz", "h2", "h"), tekst("<p>%s</p>" % leady[0].decode_contents(), "cichyj", "lead", "ld"),
                     naglowek_tekst(t(".fi-g>div:first-child h3"), "h3", "tusz", "h3", "h3"), tekst("<p>%s</p>" % leady[1].decode_contents(), "cichyj", "lead", "ld"),
                     link_lk(lk1[0], lk1[1], "tusz")], "kol", tytul="Firma: opis")
    tabela = str(ZUPA.select_one(".tabela")).replace('class="sr-only"', 'class="screen-reader-text"')
    karta = kontener([naglowek_tekst(t(".fi-c h3"), "h3", "tusz", "h3", "h3"), tekst("<p>%s</p>" % t(".fi-c>p"), "cichyj", "tekst", "wst"),
                      tekst(tabela, "tusz", "tekst", "tab"), link_lk(lk2[0], lk2[1], "tusz")], "cennik", tytul="Firma: cennik")
    css = rozmiar("h", "font-size:clamp(2.1rem,3.8vw,4rem);letter-spacing:-.045em") + """selector .wew{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:4rem;align-items:start;max-width:82rem;margin-inline:auto;width:100%}
selector .wew>.e-con{width:auto;min-width:0;align-items:flex-start}
selector .h{margin-bottom:1.5rem}selector .kol .h3{margin:2rem 0 .8rem}
selector .ld p{font-size:1.125rem;max-width:52ch}selector .lk{margin-top:1rem}
selector .cennik{background:var(--sciana);border-radius:1.2rem;padding:2rem;box-shadow:inset 0 0 0 2px var(--z),0 1rem 2.5rem color-mix(in oklab,var(--ciemny) 10%,transparent)}
selector .cennik>.elementor-element{width:100%}selector .cennik>.lk{width:auto}
selector .cennik>.h3{margin-bottom:.8rem}selector .wst{margin-bottom:1rem}
selector .tab table{width:100%;margin:0;border-collapse:collapse;text-align:left;font-size:inherit}
selector .tab table th,selector .tab table td{padding:.8rem 1rem .8rem 0;border:0;border-bottom:1px solid var(--c-line);vertical-align:top;background:none;font-weight:500;line-height:1.6}
selector .tab table td{text-align:right;font-weight:700;padding-block:.55rem;padding-right:0;width:1%;white-space:nowrap}
selector .tab .metka{display:inline-block;width:max-content;max-width:100%;padding:.3em .7em .3em 1.7em;border-radius:2em .35em .35em 2em;background:radial-gradient(circle at .8em 50%,var(--sciana) .22em,transparent .25em),var(--z);color:var(--ciemny);line-height:1.15}
selector .tab .nowrap{white-space:nowrap}
@media(max-width:1024px){selector .wew{grid-template-columns:minmax(0,1fr);gap:3rem}selector .cennik{padding:1.2rem 1rem}
""" + rozmiar("h", "font-size:1.6rem;letter-spacing:-.03em") + """selector .tab table th,selector .tab table td{vertical-align:middle}selector .tab table th{font-size:1rem;padding-right:.6rem}selector .tab table td{width:8.4rem;white-space:normal}selector .tab .nowrap{white-space:normal}selector .tab .metka{font-size:.95rem;padding:.25em .5em .25em 1.35em}}"""
    return sekcja([kontener([lewa, karta], "wew", tytul="Firma: kolumny")], "wl-firma", "Firma i ceny", css, "jasny", True, _element_id="o-firmie")


# ---------- 5. kroki ----------
def kroki():
    sek = HTML[HTML.index('<ul class="kroki"'):]
    sek = sek[:sek.index("</ul>")]
    surowe = re.findall(r'<span class="kolo">(<svg.*?</svg>)', sek, re.S)
    nazwy = ["brief", "wycena", "projekt", "realizacja"]
    karty = []
    for i, li in enumerate(ZUPA.select(".kroki li")):
        p = li.select_one("p"); lk = p.select_one("a"); dod = None
        if lk:
            dod = link_lk(lk.get_text().strip(), lk["href"], "bialy", "lk kr-l")
            lk.extract()
        ik = widget("icon", "kolo", {"primary_color": kolor("zolty")}, selected_icon=ikona_svg(nazwy[i], surowe[i]), align="left")
        tytul = li.select_one("h3").get_text()
        karty.append(kontener([ik, naglowek_tekst(tytul, "h3", "bialy", "h3", "h3"), tekst("<p>%s</p>" % p.decode_contents(), "cichyc", "tekst", "op")]
                              + ([dod] if dod else []), "krok", tytul="Krok: " + tytul))
        if lk: p.append(lk)
    css = """selector .wew{max-width:82rem;margin-inline:auto;width:100%}
selector .kroki{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:2rem;margin-block:3.5rem 2rem;position:relative;view-timeline:--k block}
selector .kroki::before,selector .kroki::after{content:"";display:block;position:absolute;BEZ;inset:2rem 0 auto;height:3px}
selector .kroki::before{background:var(--z);box-shadow:0 0 1.2rem var(--z);transform-origin:left;z-index:1}
selector .kroki::after{background:var(--c-line)}
selector .krok{position:relative;z-index:2;width:auto;min-width:0;align-items:flex-start;align-content:start}
selector .kolo{width:4rem;height:4rem}selector .kolo .elementor-widget-container,selector .kolo .elementor-icon-wrapper{display:block;line-height:0}
selector .kolo .elementor-icon{display:grid;place-items:center;width:4rem;height:4rem;border-radius:50%;background:var(--panel);font-size:1.9rem;box-shadow:0 0 2.2rem color-mix(in oklab,var(--z) 28%,transparent)}
selector .kolo .elementor-icon svg{width:1.9rem;height:1.9rem}
selector .krok .h3{margin:1.4rem 0 .6rem}
selector .kr-l{margin-top:.4rem}
@supports(animation-timeline:view()){@media(prefers-reduced-motion:no-preference){EDIT selector .kroki::before{animation:wl-linia linear both;animation-timeline:--k;animation-range:entry 30% cover 42%}}}
@keyframes wl-linia{from{scale:0 1}to{scale:1 1}}
@keyframes wl-linia-y{from{scale:1 0}to{scale:1 1}}
@media(max-width:1024px){selector .kroki{grid-template-columns:minmax(0,1fr)}selector .kroki::before,selector .kroki::after{inset:0 auto 0 2rem;width:3px;height:auto;transform-origin:top}
selector .krok{display:grid;grid-template-columns:4rem minmax(0,1fr);column-gap:1.2rem}selector .krok>.elementor-element{grid-column:2;width:auto}selector .krok>.kolo{grid-column:1;grid-row:1/3;width:4rem}selector .krok .h3{margin:.4rem 0}
@supports(animation-timeline:view()){@media(prefers-reduced-motion:no-preference){EDIT selector .kroki::before{animation-name:wl-linia-y}}}}"""
    return sekcja([kontener([naglowek_tekst(t(".kr-s h2"), "h2", "bialy", "h2", "h"), kontener(karty, "kroki", tytul="Kroki: lista")], "wew", tytul="Kroki: środek")],
                  "wl-kroki", "Kroki", css, "sciana")


# ---------- 6. opieka ----------
def opieka():
    przyciski = ZUPA.select(".wo-t button"); panele = ZUPA.select(".wo-p>li")
    karty, tytuly = [], []
    for i, (b, li) in enumerate(zip(przyciski, panele)):
        nazwa = li.select_one("h3").get_text()
        sm = b.select_one("small")
        tytuly.append({"_id": "wlt%04d" % i, "tab_title": nazwa + (" <small>%s</small>" % sm.get_text() if sm else "")})
        reszta = str(li.select_one(".wo-c")) + str(li.select_one(".wo-c").find_next_sibling("p")) + str(li.select_one(".bl-l"))
        k = kontener([naglowek_tekst(nazwa, "h3", "tusz", "h3", "h3"), tekst(reszta, "tusz", "tekst", "tresc")], "pak", tytul="Pakiet: " + nazwa)
        k["isInner"] = True
        karty.append(k)
    lk = a(".wo-a .lk")
    lewa = kontener([naglowek_tekst(t(".wo h2"), "h2", "tusz", "h2s", "h"), link_lk(lk[0], lk[1], "tusz"),
                     tekst("<p>%s</p>" % wn(".wo-o"), "cichyj", "tekst", "wst")], "lewa", tytul="Opieka: opis")
    tabs = widget("nested-tabs", "taby", elements=karty, tabs=tytuly, breakpoint_selector="none", tabs_title_tag="div")
    # domyślnie otwarty trzeci pakiet („Opiekun”)
    skrypt = widget("html", "skrypt", html="""<script>
(function(start){ if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start(); })(function(){
  if (document.body.classList.contains('elementor-editor-active')) return;
  var n = 0, z = setInterval(function () {
    var t = document.querySelectorAll('.wl-opieka .e-n-tab-title')[2];
    if (t && t.getAttribute('aria-selected') !== 'true') t.click();
    if (++n > 40 || (t && t.getAttribute('aria-selected') === 'true')) clearInterval(z);
  }, 150);
});
</script>""")
    css = """selector .wew{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);column-gap:clamp(2rem,5vw,5rem);row-gap:0;align-items:end;align-content:center;max-width:82rem;margin-inline:auto;width:100%}
selector .lewa{grid-column:1;grid-row:1;width:auto;align-items:flex-start}
selector .taby,selector .taby>.elementor-widget-container,selector .taby .e-n-tabs{display:contents}
selector .skrypt{display:none}
selector .lewa .lk{margin-block:1.2rem}selector .wst{margin-bottom:1.5rem;max-width:46ch}
selector .h .elementor-heading-title{line-height:1.05}
selector .taby .e-n-tabs-heading{grid-column:1;grid-row:2;display:grid;gap:.7rem;padding:1rem;margin:0;border-radius:1.4rem;background:var(--sciana);overflow:visible;width:100%;grid-template-columns:minmax(0,1fr);justify-content:stretch}
selector .taby .e-n-tabs-heading .e-n-tab-title{display:flex;flex-direction:row;justify-content:flex-start;gap:1.2rem;align-items:center;width:100%;min-height:4.25rem;margin:0;padding:.6rem 1.2rem;border:0;border-radius:1rem;background:var(--panel)!important;color:var(--tekst-1);text-align:left}
selector .taby .e-n-tabs-heading .e-n-tab-title::before{content:"";flex:none;width:4rem;height:2.2rem;border-radius:2rem;background:radial-gradient(circle at 1.1rem 50%,var(--ciemny) .8rem,transparent .85rem),var(--zgaszony)}
selector .taby .e-n-tabs-heading .e-n-tab-title[aria-selected=true]{box-shadow:inset 0 0 0 2px var(--z)}
selector .taby .e-n-tabs-heading .e-n-tab-title[aria-selected=true]::before{background:radial-gradient(circle at calc(100% - 1.1rem) 50%,var(--ciemny) .8rem,transparent .85rem),var(--z);box-shadow:0 0 1.4rem color-mix(in oklab,var(--z) 60%,transparent)}
selector .taby .e-n-tab-title-text{display:block;font:800 1.5rem/1.1 "WL Archivo",sans-serif;color:var(--tekst-1);text-align:left}
selector .taby .e-n-tab-title-text small,selector .taby .e-n-tabs-heading small{display:block;font:600 .875rem/1.3 "WL Familjen",sans-serif;color:var(--cichy);margin-top:.2rem}
selector .taby .e-n-tabs-content{grid-column:2;grid-row:1/3;align-self:end;width:100%;min-width:0;padding:0;border:0}
selector .pak.pak{padding:clamp(1.5rem,3vw,2.5rem);border:0;border-radius:1.4rem;background:var(--sciana);align-items:flex-start}
selector .pak>.elementor-element{width:100%}
selector .pak .h3 .elementor-heading-title{font-size:2rem}
selector .tresc .wo-c{margin:.8rem 0 1.2rem}
selector .tresc .wo-c b{font:800 2rem/1.15 "WL Archivo Expanded",sans-serif;margin-right:.5rem}
selector .tresc .metka{display:inline-block;width:max-content;max-width:100%;padding:.3em .7em .3em 1.7em;border-radius:2em .35em .35em 2em;background:radial-gradient(circle at .8em 50%,var(--sciana) .22em,transparent .25em),var(--z);color:var(--ciemny);line-height:1.15}
selector .tresc ul{list-style:none;padding:0;margin:1rem 0 0;display:grid;gap:.6rem}
selector .tresc li{position:relative;padding-left:1.7rem}
selector .tresc li::before{content:"";position:absolute;left:0;top:.62em;width:.55rem;height:.55rem;border-radius:50%;background:var(--z);box-shadow:0 0 .8rem var(--z)}
@media(max-width:1024px){selector .wew{grid-template-columns:minmax(0,1fr);row-gap:1rem}selector .lewa{grid-column:1;grid-row:auto}
selector .taby .e-n-tabs-heading{grid-column:1;grid-row:auto;grid-template-columns:repeat(2,minmax(0,1fr));padding:.6rem}
selector .taby .e-n-tabs-heading .e-n-tab-title{gap:.6rem;padding:.5rem .7rem;min-width:0}
selector .taby .e-n-tab-title-text{font-size:1.05rem}selector .taby .e-n-tab-title-text small{font-size:.75rem}
selector .taby .e-n-tabs-heading .e-n-tab-title::before{width:2.6rem;height:1.5rem;background:radial-gradient(circle at .75rem 50%,var(--ciemny) .5rem,transparent .55rem),var(--zgaszony)}
selector .taby .e-n-tabs-heading .e-n-tab-title[aria-selected=true]::before{background:radial-gradient(circle at calc(100% - .75rem) 50%,var(--ciemny) .5rem,transparent .55rem),var(--z)}
selector .taby .e-n-tabs-content{grid-column:1;grid-row:auto}}"""
    return sekcja([kontener([lewa, tabs, skrypt], "wew", tytul="Opieka: układ")], "wl-opieka", "Opieka", css, "jasny", True,
                  pad=("clamp(3.5rem,8vh,6rem)", "clamp(1.25rem,4vw,4rem)"))


# ---------- 7. test „WordPress czy HTML” ----------
def test_wp():
    wew = ZUPA.select_one(".wy .wew")
    html = "".join(str(x) for x in wew.find_all(recursive=False) if x.name != "h2").replace('href="/strony-html/"', 'href="%s"' % STRONY_HTML)
    js = (R / "projekt/sekcje/pd-wybor.js").read_text().strip().replace('document.querySelector(".wy")', 'document.querySelector(".wl-test")')
    assert js.startswith("(() => {") and js.endswith("})();")
    js = "(function(start){ if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start(); })(() => {\n  if (document.body.classList.contains('elementor-editor-active')) return;" + js[len("(() => {"):-len("})();")] + "});"
    css = (R / "projekt/sekcje/pd-wybor.css").read_text()
    css = "\n".join(l for l in css.splitlines() if not l.startswith((".wy.sek", ".wy h2", "@media")))
    css = css.replace(".wy[", "selector[")
    css = re.sub(r"(^|[{}])\s*([^{}@]+)\{", lambda m: m.group(1) + ",".join(x.strip() if x.strip().startswith("selector") else "selector " + x.strip() for x in m.group(2).split(",")) + "{", css, flags=re.M)
    css = css.replace("oklch(0% 0 0/.4)", "color-mix(in oklab,var(--ciemny) 40%,transparent)")
    css = rozmiar("h", "font-size:clamp(1.9rem,3.6vw,3.6rem)") + """selector{text-align:center}selector .h{margin-bottom:2rem}
selector .wew{max-width:82rem;margin-inline:auto;width:100%}
selector h3{margin:0;font-family:"WL Archivo Expanded",sans-serif;font-weight:800;font-size:1.375rem;line-height:1.2;letter-spacing:-.01em;color:inherit;text-wrap:balance}
selector ul{list-style:none;padding:0}
selector .wew{font-family:"WL Familjen",sans-serif;font-size:1.0625rem;line-height:1.6}
selector button{font:inherit;color:inherit}
selector .ik{width:1.5em;height:1.5em}
selector .wy-a .b{display:inline-flex;align-items:center;justify-content:center;min-height:3.5rem;padding:1rem 1.8rem;border-radius:10rem;font-weight:700;background:var(--z);color:var(--ciemny)}
selector .wy-a .lk{display:inline-flex;gap:.6rem;align-items:center;min-height:2.75rem;font-weight:700;color:inherit}
""" + css + """
@media(max-width:767px){selector .wy-por,selector .wy-o{grid-template-columns:minmax(0,1fr)}selector .wy-sw{gap:.6rem}selector .wy-sw span{width:5.5rem}}"""
    return sekcja([kontener([naglowek_tekst(t(".wy h2"), "h2", "bialy", "h2", "h"),
                             widget("html", "quiz", html=html + "\n<script>\n" + js + "\n</script>")], "wew", tytul="Test: środek")],
                  "wl-test", "Test WordPress czy HTML", css, "sciana", pad=("clamp(3.5rem,8vh,6rem)", "clamp(1.25rem,4vw,4rem)"))


# ---------- 8. FAQ ----------
def faq():
    pytania, odp = [], []
    for i, d in enumerate(ZUPA.select(".fq details")):
        q = d.select_one("summary").get_text().strip()
        pytania.append({"_id": "wlf%04d" % i, "item_title": q})
        k = kontener([tekst("<p>%s</p>" % d.select_one("p").decode_contents(), "cichyj", "tekst", "odp")], "poz", tytul=f"Odpowiedź {i + 1}")
        k["isInner"] = True
        odp.append(k)
    acc = widget("nested-accordion", "acc", elements=odp, items=pytania, title_tag="h3", faq_schema="yes", max_items_expended="one", default_state="expanded")
    lki = ZUPA.select(".fq-d a")
    lewa = kontener([naglowek_tekst(t(".fq h2"), "h2", "tusz", "h2s", "h"),
                     kontener([tekst("<p>%s</p>" % t(".fq-d p"), "tusz", "przyc", "dop"), link_lk(lki[0].get_text().strip(), lki[0]["href"], "tusz"),
                               naglowek_tekst(lki[1].get_text().strip(), "div", "tusz", "przyc", "tel", url=lki[1]["href"])], "dod", tytul="FAQ: linki")],
                    "lewa", tytul="FAQ: nagłówek")
    css = rozmiar("h", "font-size:clamp(2rem,3.6vw,3.6rem)") + """selector .wew{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:3rem;align-items:start;max-width:82rem;margin-inline:auto;width:100%}
selector .lewa{width:auto;min-width:0}selector .acc{width:100%;min-width:0}
selector .dod{margin-top:2rem;gap:.3rem;align-items:flex-start}selector .dod>.elementor-element{width:auto}
selector .dop .elementor-widget-container,selector .dop p{font-size:1.125rem}
selector .tel a{display:inline-flex;align-items:center;gap:.6rem;min-height:2.75rem;white-space:nowrap;color:inherit}
selector .tel a::before{content:"";width:1.5em;height:1.5em;background:currentColor;-webkit-mask:TEL center/contain no-repeat;mask:TEL center/contain no-repeat}
selector .acc .e-n-accordion{display:block}
selector .acc .e-n-accordion-item{background:var(--sciana);border-radius:1.2rem;padding:0 1.5rem;margin:0 0 .7rem;transition:box-shadow .3s}
selector .acc .e-n-accordion-item[open]{box-shadow:inset 0 0 0 2px var(--z),0 1rem 2.5rem color-mix(in oklab,var(--ciemny) 10%,transparent)}
selector .acc .e-n-accordion-item>.e-n-accordion-item-title{display:flex;justify-content:space-between;gap:1rem;align-items:center;min-height:3.75rem;padding:.8rem 0;border:0;border-radius:0;background:none;cursor:pointer}
selector .acc .e-n-accordion-item-title-header{flex:1;margin:0}
selector .acc .e-n-accordion-item-title-header .e-n-accordion-item-title-text{margin:0;font:700 1.125rem/1.6 "WL Familjen",sans-serif;letter-spacing:0;color:var(--tekst-1)}
selector .acc .e-n-accordion-item-title-icon{display:none}
selector .acc .e-n-accordion-item-title::before{content:"";order:2;flex:none;width:.9rem;height:.9rem;border-radius:50%;background:var(--zgaszony);transition:.2s}
selector .acc .e-n-accordion-item[open]>.e-n-accordion-item-title::before{background:var(--z);box-shadow:0 0 1rem var(--z)}
selector .acc .e-n-accordion-item-title::after{content:"+" / "";order:3;flex:none;width:1rem;text-align:center;font-size:1.6rem;line-height:1;font-weight:400;color:var(--tekst-1)}
selector .acc .e-n-accordion-item[open]>.e-n-accordion-item-title::after{content:"−" / ""}
selector .acc .poz.poz{padding:0;border:0;background:none}
selector .acc .odp{padding-bottom:1.3rem}
@media(max-width:1024px){selector .wew{grid-template-columns:minmax(0,1fr)}}"""
    return sekcja([kontener([lewa, acc], "wew", tytul="FAQ: kolumny")], "wl-faq", "FAQ", css.replace("TEL", maska('class="mn-tel"')), "jasny", True)


# ---------- 9. kontakt ----------
def kontakt():
    lk = a(".ko-a .lk"); bt = a(".ko-a .b")
    prawa = kontener([tekst("<p>%s</p>" % wn(".ko .lead"), "cichyc", "lead", "ld"),
                      kontener([przycisk(*bt), link_lk(lk[0], lk[1], "bialy")], "akcje", tytul="Kontakt: przycisk i link", flex_direction="row"),
                      tekst("<p>%s</p>" % str(ZUPA.select_one('.ko a[href^="mailto:"]')), "bialy", "tekst", "mail")], "prawa", tytul="Kontakt: treść")
    css = rozmiar("h", "font-size:clamp(2.4rem,5.4vw,5.6rem);letter-spacing:-.05em") + """selector .wew{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:3rem;align-items:end;max-width:82rem;margin-inline:auto;width:100%}
selector .wew>.elementor-element{width:auto;min-width:0}
selector .ld p{max-width:52ch}
selector .akcje{flex-direction:row;flex-wrap:wrap;gap:1.5rem;align-items:center;margin-block:1.8rem 1rem}selector .akcje>.elementor-element{width:auto}
selector .mail a{color:inherit;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:.25em;text-decoration-color:color-mix(in oklab,currentColor 40%,transparent)}
@media(max-width:1024px){selector .wew{grid-template-columns:minmax(0,1fr);gap:1.5rem}}"""
    return sekcja([kontener([naglowek_tekst(t(".ko h2"), "h2", "bialy", "h2", "h"), prawa], "wew", tytul="Kontakt: kolumny")],
                  "wl-kontakt", "Kontakt", css, "noc", pad=("clamp(4.5rem,10vh,7.5rem)", "clamp(1.25rem,4vw,4rem)", "2rem"), _element_id="kontakt")
