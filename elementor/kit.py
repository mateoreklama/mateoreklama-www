#!/usr/bin/env python3
"""Ustawienia witryny jako kit Elementora (Elementor > Narzędzia > Website Templates > Import).
Kolory, style pisma, fonty (Custom Fonts, Pro), nagłówek, stopka i strona główna w jednym ZIP-ie.
  kit-wlacznik.zip        dokłada kolory i style „WŁ”, nie rusza starych podstron (na działającą mateoreklama.pl)
  kit-wlacznik-pelny.zip  ustawia też kolory i fonty systemowe, H1–H6, linki i przyciski (czysty WordPress albo po przebudowie podstron)
Szablony nie mają warunków wyświetlania: po imporcie nic się nie zmienia na stronie, dopóki ich nie włączysz."""
import copy, json, zipfile
from pathlib import Path

E = Path(__file__).resolve().parent
ADRES = "https://mateoreklama.pl/wp-content/uploads/"
KOLORY = {
    "wlzolty": ("WŁ Żółty (akcent)", "#FFC937"), "wlnoc": ("WŁ Noc (tło ciemne)", "#0D0F13"), "wlsciana": ("WŁ Ściana (tło ciemne 2)", "#171A20"),
    "wlpanel": ("WŁ Panel (karta ciemna)", "#20242B"), "wlbialy": ("WŁ Tekst na ciemnym", "#F4F2EB"), "wlcichyc": ("WŁ Opis na ciemnym", "#D8D6CE"),
    "wlliniac": ("WŁ Linia na ciemnym", "#424853"), "wljasny": ("WŁ Papier (tło jasne)", "#F7F6F0"), "wljasny2": ("WŁ Papier 2 (karta jasna)", "#ECEAE1"),
    "wlpanelj": ("WŁ Panel jasny", "#FDFCF9"), "wltusz": ("WŁ Tekst na jasnym", "#181B20"), "wlcichyj": ("WŁ Opis na jasnym", "#434852"),
    "wlliniaj": ("WŁ Linia na jasnym", "#CAC7BD"), "wlczarny": ("WŁ Czarny (na żółtym)", "#101214"), "wlzgasz": ("WŁ Zgaszony", "#727882"),
}
AE, AR, FA = "WL Archivo Expanded", "WL Archivo", "WL Familjen"
# id: (nazwa, krój, grubość, rozmiar, interlinia em, światło em, {ekran: (rozmiar, światło)})
PISMO = {
    "wlh1": ("WŁ H1", AE, 800, "clamp(2.7rem,5.2vw,6rem)", 1, -.035),
    "wlh2": ("WŁ H2", AE, 800, "clamp(2.1rem,4.4vw,4.6rem)", 1.05, -.035),
    "wlh2u": ("WŁ H2 usługi", AE, 800, "clamp(1.5rem,2.4vw,2.2rem)", 1.05, -.02),
    "wlh2o": ("WŁ H2 opinie", AE, 800, "clamp(2.6rem,4.6vw,5.2rem)", 1.05, -.05),
    "wlh2f": ("WŁ H2 firma", AE, 800, "clamp(2.1rem,3.8vw,4rem)", 1.05, -.045, {"tablet": ("1.6rem", -.03)}),
    "wlh2s": ("WŁ H2 opieka", AE, 800, "clamp(2rem,3.8vw,3.8rem)", 1.05, -.035),
    "wlh2t": ("WŁ H2 test", AE, 800, "clamp(1.9rem,3.6vw,3.6rem)", 1.05, -.035),
    "wlh2q": ("WŁ H2 FAQ", AE, 800, "clamp(2rem,3.6vw,3.6rem)", 1.05, -.035),
    "wlh2k": ("WŁ H2 kontakt", AE, 800, "clamp(2.4rem,5.4vw,5.6rem)", 1.05, -.05),
    "wlh3": ("WŁ H3", AE, 800, "1.375rem", 1.2, -.01),
    "wlh3p": ("WŁ H3 pakiet", AE, 800, "2rem", 1.2, -.01),
    "wlusluga": ("WŁ Nazwa usługi", AE, 800, "clamp(2rem,min(5.4vw,8.6svh),6rem)", 1.1, -.045),
    "wltel": ("WŁ Telefon w stopce", AE, 800, "clamp(1.9rem,7.4vw,6.6rem)", 1, -.045),
    "wlzakl": ("WŁ Zakładka", AR, 800, "1.5rem", 1.1, 0, {"tablet": ("1.05rem", 0)}),
    "wlcytat": ("WŁ Cytat", AR, 700, "clamp(1.15rem,1.5vw,1.45rem)", 1.3, -.02),
    "wltekst": ("WŁ Tekst", FA, 400, "1.0625rem", 1.6, 0),
    "wlwiekszy": ("WŁ Tekst większy", FA, 400, "1.125rem", 1.6, 0),
    "wllead": ("WŁ Lead", FA, 400, "1.2rem", 1.6, 0),
    "wlleadh": ("WŁ Lead hero", FA, 400, "1.2rem", 1.6, 0, {"tablet": ("1.0625rem", 0)}),
    "wlopis": ("WŁ Opis usługi", FA, 400, "1.2rem", 1.45, 0, {"tablet": ("1rem", 0)}),
    "wlpyt": ("WŁ Pytanie", FA, 700, "1.125rem", 1.6, 0),
    "wlprzyc": ("WŁ Przycisk i link", FA, 700, "1.0625rem", 1.6, 0),
    "wlmaly": ("WŁ Mały", FA, 500, ".9375rem", 1.6, 0),
}
FONTY = {AE: {800: "archivo-expanded-800"}, AR: {700: "archivo-700", 800: "archivo-800"},
         FA: {400: "familjen-grotesk-400", 500: "familjen-grotesk-500", 600: "familjen-grotesk-600", 700: "familjen-grotesk-700"}}


def rozm(v):
    """Zwykłe rem jako liczba (suwak w panelu), clamp jako zapis własny."""
    return {"unit": "rem", "size": float(v[:-3]), "sizes": []} if v.endswith("rem") and "(" not in v else {"unit": "custom", "size": v, "sizes": []}


def styl(_id, t):
    p = "typography_"
    d = {"_id": _id, "title": t[0], p + "typography": "custom", p + "font_family": t[1], p + "font_weight": str(t[2]), p + "font_size": rozm(t[3]),
         p + "line_height": {"unit": "em", "size": t[4], "sizes": []}, p + "letter_spacing": {"unit": "em", "size": t[5], "sizes": []}}
    for ek, (r, ls) in (t[6] if len(t) > 6 else {}).items():
        d[p + "font_size_" + ek] = rozm(r); d[p + "letter_spacing_" + ek] = {"unit": "em", "size": ls, "sizes": []}
    return d


def ustawienia(pelny):
    u = {"custom_colors": [{"_id": i, "title": n, "color": k} for i, (n, k) in KOLORY.items()],
         "custom_typography": [styl(i, t) for i, t in PISMO.items()]}
    if pelny:
        sysk = (("primary", "Primary", "wltusz"), ("secondary", "Secondary", "wlcichyj"), ("text", "Text", "wlcichyj"), ("accent", "Accent", "wlzolty"))
        sysp = (("primary", "Primary", "wlh2"), ("secondary", "Secondary", "wlh3"), ("text", "Text", "wltekst"), ("accent", "Accent", "wlprzyc"))
        u["system_colors"] = [{"_id": i, "title": n, "color": KOLORY[k][1]} for i, n, k in sysk]
        u["system_typography"] = [styl(i, (n,) + PISMO[p][1:]) for i, n, p in sysp]
        g = {"body_color": "c:wlcichyj", "body_typography_typography": "t:wltekst", "link_normal_color": "c:wltusz", "link_hover_color": "c:wlcichyj",
             "button_typography_typography": "t:wlprzyc", "button_text_color": "c:wlczarny", "button_background_color": "c:wlzolty",
             "button_hover_text_color": "c:wlczarny", "button_hover_background_color": "c:wlzolty"}
        for n, p in zip(range(1, 7), ("wlh1", "wlh2", "wlh3", "wlpyt", "wlpyt", "wlpyt")):
            g["h%d_color" % n] = "c:wltusz"; g["h%d_typography_typography" % n] = "t:" + p
        u["__globals__"] = {k: "globals/%s?id=%s" % ("colors" if v[0] == "c" else "typography", v[2:]) for k, v in g.items()}
        r = lambda *v: {"unit": "px", **dict(zip(("top", "right", "bottom", "left"), map(str, v))), "isLinked": len(set(v)) == 1}
        u.update(button_background_background="classic", button_hover_background_background="classic", button_border_border="none", button_padding=r(16, 29, 16, 29),
                 button_border_radius=r(999, 999, 999, 999), image_border_radius=r(0, 0, 0, 0), container_width={"unit": "px", "size": 1312, "sizes": []})
    return u


def fonty():
    out = []
    for n, (rodz, wagi) in enumerate(FONTY.items()):
        url = {w: ADRES + "wl-fonty/%s.woff2" % p for w, p in wagi.items()}
        out.append({"ID": 9800 + n, "post_title": rodz, "post_content": "", "post_status": "publish", "font_type": "static",
                    "font_files": [{"font_type": "static", "font_weight": str(w), "font_style": "normal", "woff2": {"id": "", "url": a}} for w, a in url.items()],
                    "font_face": "\n".join("@font-face{font-family:'%s';font-style:normal;font-weight:%d;font-display:swap;src:url('%s') format('woff2')}" % (rodz, w, a) for w, a in url.items()),
                    "font_variables": [], "font_variable_ranges": [], "attachments": []})
    return out


def z_id(tresc, nr):
    """Stałe numery zdjęć, żeby import nie dodawał tego samego pliku kilka razy."""
    def idz(x):
        if isinstance(x, dict):
            u = x.get("url")
            if isinstance(u, str) and "/uploads/wl/" in u: x["id"] = nr.setdefault(u, 990001 + len(nr))
            for y in x.values(): idz(y)
        elif isinstance(x, list):
            for y in x: idz(y)
    idz(tresc); return tresc


def zbuduj(plik, pelny):
    szablony = {9701: ("header", "naglowek.json"), 9702: ("footer", "stopka.json"), 9703: ("page", "strona-glowna.json")}
    pliki, spis, nr = {}, {}, {}
    for i, (typ, p) in szablony.items():
        s = json.loads((E / p).read_text())
        pliki["templates/%d.json" % i] = {"content": z_id(copy.deepcopy(s["content"]), nr), "settings": [], "metadata": []}
        spis[str(i)] = {"title": s["title"], "doc_type": typ, "thumbnail": False, **({"location": typ} if typ != "page" else {})}
    ma = {"theme": False, "globalColors": True, "globalFonts": True, "themeStyleSettings": pelny, "generalSettings": pelny, "experiments": True,
          "customCode": False, "customIcons": False, "customFonts": True}
    ekspe = {n: {"name": n, "title": n, "state": "active", "default": "active", "release_status": "stable"} for n in ("container", "nested-elements", "mega-menu")}
    pliki["site-settings.json"] = {"content": [], "settings": ustawienia(pelny), "metadata": [], "experiments": ekspe}
    pliki["custom-fonts.json"] = fonty()
    nazwa = "Włącznik pełny" if pelny else "Włącznik"
    pliki["manifest.json"] = {"name": plik[:-4], "title": nazwa, "description": "MATEOREKLAMA, strona główna", "author": "MATEOREKLAMA", "version": "3.0",
                              "elementor_version": "4.4.4", "created": "2026-12-27 12:00:00", "thumbnail": False, "site": "https://mateoreklama.pl",
                              "site-settings": ma, "templates": spis, "plugins": []}
    with zipfile.ZipFile(E / plik, "w", zipfile.ZIP_DEFLATED) as z:
        for n, d in pliki.items():
            z.writestr(zipfile.ZipInfo(n, (2026, 12, 27, 12, 0, 0)), json.dumps(d, ensure_ascii=False), zipfile.ZIP_DEFLATED)


def main():
    zbuduj("kit-wlacznik.zip", False); zbuduj("kit-wlacznik-pelny.zip", True)
    uzyte = set(__import__("re").findall(r"globals/(?:colors|typography)\?id=(\w+)", "".join((E / p).read_text() for p in ("naglowek.json", "stopka.json", "strona-glowna.json"))))
    brak = uzyte - set(KOLORY) - set(PISMO)
    print("kit: style", len(PISMO), "kolory", len(KOLORY), "brakujące globalne:", brak or "brak", "nieużyte style:", sorted(set(PISMO) - uzyte))


if __name__ == "__main__": main()
