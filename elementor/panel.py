"""Przenosi proste reguły układu z Custom CSS sekcji do pól panelu Elementora (z wartościami dla tabletu i telefonu).
Przenoszone: odstępy, kolumny, wyrównanie, kierunek, szerokości, tła z globalnych, zaokrąglenia, min. wysokość, miejsce w siatce.
W CSS zostaje to, czego panel nie ma: ::before/::after, hover, animacje, maski, cienie z kolorów globalnych.
Reguła znika z CSS tylko wtedy, gdy trafiła do panelu u wszystkich elementów, których dotyczy."""
import re

EKRANY = {"(max-width:1024px)": "_tablet", "(max-width:767px)": "_mobile"}
BOKI = ("top", "right", "bottom", "left")
KIERUNKI = {"justify-content": "justify_content", "align-items": "align_items", "align-content": "align_content",
            "justify-items": "justify_items", "flex-wrap": "wrap", "flex-direction": "direction"}
licz = {"przeniesione": 0, "zostalo": 0}


def bloki(css):
    """[(nagłówek, treść)] z najwyższego poziomu; cudzysłowy i nawiasy pomijane."""
    out, i, n, start = [], 0, len(css), 0
    while i < n:
        if css[i] in "\"'":
            i = css.index(css[i], i + 1) + 1; continue
        if css[i] == "{":
            j, g = i + 1, 1
            while g:
                if css[j] in "\"'": j = css.index(css[j], j + 1)
                elif css[j] == "{": g += 1
                elif css[j] == "}": g -= 1
                j += 1
            out.append((css[start:i].strip(), css[i + 1:j - 1].strip())); i = start = j; continue
        i += 1
    return out


def dziel(s, zn):
    out, g, b, q = [], 0, "", ""
    for c in s:
        if q:
            if c == q: q = ""
        elif c in "\"'": q = c
        elif c == "(": g += 1
        elif c == ")": g -= 1
        if c == zn and not g and not q: out.append(b.strip()); b = ""
        else: b += c
    return [x for x in out + [b.strip()] if x]


def drzewo(e, rodzic=None):
    s = e["settings"]; w = e["elType"] == "widget"
    e["_r"] = rodzic
    e["_k"] = set((s.get("_css_classes" if w else "css_classes") or "").split()) | {"elementor-element"} | \
        ({"elementor-widget", "elementor-widget-" + e["widgetType"]} if w else {"e-con"})
    out = [e]
    for d in e["elements"]: out += drzewo(d, e)
    return out


def pasuje(e, czesci, korzen):
    """czesci: [(łącznik, {klasy})] od lewej, za `selector`."""
    if not czesci: return e is korzen
    lacz, kl = czesci[-1]
    if e is korzen or not kl <= e["_k"]: return False
    r = e["_r"]
    if lacz == ">": return r is not None and pasuje(r, czesci[:-1], korzen)
    while r is not None:
        if pasuje(r, czesci[:-1], korzen): return True
        r = r["_r"]
    return False


def rozbierz(sel):
    if not re.fullmatch(r"selector(\s*>?\s*\.[\w-]+(\.[\w-]+)*)*", sel): return None
    return [(m.group(1).strip() or " ", set(m.group(2).strip(".").split(".")), m.group(2).count("."))
            for m in re.finditer(r"(\s*>\s*|\s+)((?:\.[\w-]+)+)", sel[8:])]


def cztery(v):
    v = dziel(v, " ")
    return dict(zip(BOKI, (v * 4)[:4] if len(v) == 1 else (v * 2)[:4] if len(v) == 2 else v + [v[1]] if len(v) == 3 else v))


def dlugie(p, v):
    """Własność skrótowa -> [(grupa, pole, wartość)]; None = panel tego nie ma."""
    if p in ("padding", "margin"): return [(p, k, x) for k, x in cztery(v).items()]
    m = re.fullmatch(r"(padding|margin)-(top|right|bottom|left)", p)
    if m: return [(m.group(1), m.group(2), v)]
    m = re.fullmatch(r"(padding|margin)-(inline|block)", p)
    if m:
        x = dziel(v, " ") * 2
        return [(m.group(1), b, x[i]) for i, b in enumerate(("left", "right") if m.group(2) == "inline" else ("top", "bottom"))]
    if p == "gap":
        x = dziel(v, " ") * 2
        return [("gap", "row", x[0]), ("gap", "column", x[1])]
    if p in ("row-gap", "column-gap"): return [("gap", p[:-4], v)]
    if p in ("display", "grid-template-columns"): return [("siatka", p, v)]
    if p in KIERUNKI or p in ("width", "min-height", "border-radius", "background", "align-self", "grid-column", "grid-row", "-wsrodku", "position"):
        return [(p, "", v)]
    return None


def jedn(vals):
    """Wspólna jednostka z suwaka albo „custom” z pełnym zapisem."""
    r = [re.fullmatch(r"(-?[\d.]+)(px|rem|em|%|vw)?", x) for x in vals]
    if all(r):
        u = {m.group(2) for m in r if m.group(2)}
        if len(u) <= 1 and all(m.group(2) or float(m.group(1)) == 0 for m in r):
            return (u.pop() if u else "px"), [m.group(1) if m.group(1)[0] != "." else "0" + m.group(1) for m in r]
    return "custom", ["0px" if x == "0" else x for x in vals]


def wymiary(d):
    u, x = jedn([d.get(b, "0") for b in BOKI])
    return {"unit": u, **dict(zip(BOKI, x)), "isLinked": len(set(x)) == 1}


def suwak(v):
    u, x = jedn([v])
    return {"unit": u, "size": x[0] if u == "custom" else float(x[0]), "sizes": []}


def kolumny(v):
    m = re.fullmatch(r"repeat\((\d+),\s*(?:minmax\(0,\s*1fr\)|1fr)\)", v)
    if m: return {"unit": "fr", "size": int(m.group(1)), "sizes": []}
    if v in ("minmax(0,1fr)", "1fr"): return {"unit": "fr", "size": 1, "sizes": []}
    return {"unit": "custom", "size": re.sub(r"minmax\(0,\s*([\d.]+fr)\)", r"\1", v), "sizes": []}


def pola(e, grupa, w, kolory, siatka):
    """Pola panelu dla jednej grupy i ekranu; None = nie da się."""
    wid = e["elType"] == "widget"; g = "_" if wid else ""
    if grupa in ("padding", "margin"):
        if "auto" in w.values(): return None
        return {g + grupa: wymiary(w)}
    x = w.get("")
    if grupa in ("grid-column", "grid-row"):
        n = g + grupa.replace("-", "_")
        return {n: "custom", n + "_custom": x}
    if grupa == "align-self": return {"_flex_align_self": x}
    if grupa == "width":
        if x == "auto" and wid: return {"_element_width": "auto"}
        if x == "100%" and wid: return {"_element_width": "inherit"}
        if wid: return {"_element_width": "initial", "_element_custom_width": suwak(x)}
        return {"width": suwak(x)}
    if wid: return None
    if grupa == "gap":
        u, (r, k) = jedn([w.get("row", "0"), w.get("column", "0")])
        return {"grid_gaps" if siatka else "flex_gap": {"unit": u, "row": r, "column": k, "isLinked": r == k, "size": "" if u == "custom" else float(k)}}
    if grupa == "siatka":
        if set(w) == {"display"} and w["display"] == "flex": return {}
        if w.get("display") != "grid" or "grid-template-columns" not in w: return None
        return {"container_type": "grid", "grid_columns_grid": kolumny(w["grid-template-columns"]), "grid_rows_grid": {"unit": "custom", "size": "auto", "sizes": []}}
    if grupa in KIERUNKI:
        if siatka: return {"grid_" + KIERUNKI[grupa]: x.replace("flex-", "")} if "flex" not in grupa else None
        return {"flex_" + KIERUNKI[grupa]: x}
    if grupa == "position": return {} if x == "relative" else None
    if grupa == "min-height": return None if x in ("0", "0px") else {"min_height": suwak(x)}
    if grupa == "border-radius": return {"border_radius": wymiary(cztery(x))}
    if grupa == "-wsrodku": return {"width": {"unit": "custom", "size": "min(100%%,%s)" % x, "sizes": []}, "_flex_align_self": "center"}
    if grupa == "background":
        m = re.fullmatch(r"var\(--([\w-]+)\)", x)
        k = kolory.get(m.group(1)) if m else None
        return {"background_background": "classic", "__globals__": {"background_color": "globals/colors?id=" + k}} if k else None
    return None


def przenies(korzen):
    """Zmienia ustawienia drzewa i zwraca krótszy Custom CSS korzenia."""
    css = korzen["settings"]["custom_css"]
    el = drzewo(korzen)
    kolory = dict(re.findall(r"--([\w-]+):var\(--e-global-color-(\w+)\)", css.split("}")[0]))
    kolory.update({"e-global-color-" + k: k for k in kolory.values()})
    bok = re.search(r"--bok:([^;}]+)", css); bok = bok.group(1) if bok else ""
    reguly, uklad = [], []            # uklad: kolejność do złożenia CSS

    def reguly_z(tekst, ekran, cel):
        for nag, tr in bloki(tekst):
            sel = dziel(nag, ","); cz = [rozbierz(s) for s in sel]
            if all(re.match(r"selector \.(bt|lk)\b", x) and not any(x.split(".")[1].split(" ")[0].split(":")[0] in e["_k"] for e in el) for x in sel): continue
            r = {"nag": nag, "dekl": [], "ekran": ekran}
            for d in dziel(tr, ";"):
                p, v = (x.strip() for x in d.split(":", 1)); r["dekl"].append([p, v, True])
            if None not in cz:
                traf = [[e for e in el if pasuje(e, [(a, b) for a, b, _ in c], korzen)] for c in cz]
                if all(traf):
                    r["traf"] = [(e, sum(n for _, _, n in c)) for c, t in zip(cz, traf) for e in t]
            cel.append(r); reguly.append(r)

    for nag, tr in bloki(css):
        ek = EKRANY.get(re.sub(r"^@media\s*|\s", "", nag)) if nag.startswith("@media") else None
        if ek:
            wn = []; uklad.append((nag, wn)); reguly_z(tr, ek, wn)
        elif nag.startswith("@"): uklad.append((nag, tr))
        else: reguly_z(nag + "{" + tr + "}", "", uklad)

    # kaskada: (element, grupa) -> [(ekran, pole, waga, kolejność, wartość, deklaracja)]
    kask = {}
    for n, r in enumerate(reguly):
        for e, waga in r.get("traf", []):
            for d in r["dekl"]:
                if "!important" in d[1]: continue
                for gr, pole, v in dlugie(d[0], d[1].replace("var(--bok)", bok)) or []:
                    kask.setdefault((id(e), gr), []).append((r["ekran"], pole, waga, n, v, d))
    po_id = {id(e): e for e in el}
    dekl = {}                         # deklaracja -> klucze, które muszą się udać
    for k, l in kask.items():
        for x in l: dekl.setdefault(id(x[5]), (x[5], set()))[1].add(k)
    for r in reguly:                  # reguła trafiająca tylko częściowo w panel nie może zniknąć
        for d in r["dekl"]:
            if id(d) not in dekl: d[2] = True

    def zwyciezcy(k, ekrany):
        w = {}
        for ek, pole, waga, n, v, d in kask[k]:
            if ek in ekrany and (pole not in w or (waga, n) >= w[pole][0]): w[pole] = ((waga, n), v)
        return {p: x[1] for p, x in w.items()}

    def zbuduj(k, siatki):
        e = po_id[k[0]]; out = {}; pop = None
        for ek, ile in (("", ("",)), ("_tablet", ("", "_tablet")), ("_mobile", ("", "_tablet", "_mobile"))):
            w = zwyciezcy(k, ile)
            if ek and w == pop: continue
            if not w: pop = w; continue
            if k[1] == "margin" and e["elType"] == "widget" and pop is None and all(v in ("0", "0px") for v in w.values()):
                pop = w; continue     # zero to i tak domyślna wartość
            p = pola(e, k[1], w, kolory, k[0] in siatki)
            if p is None: return None
            if ek and pop in (None, {}) and k[1] == "siatka": return None
            for a, b in p.items():
                if a == "__globals__" and ek: return None
                if a in ("container_type", "grid_rows_grid", "background_background") and ek: continue
                out[a if a == "__globals__" else a + ek] = b
            pop = w
        return out

    siatki = {k[0] for k in kask if k[1] == "siatka" and zbuduj(k, set())}
    dobre = {k for k in kask if zbuduj(k, siatki) is not None}
    while True:
        zle = set()
        for d, ks in dekl.values():
            # deklaracja zostaje w CSS, jeśli choć jeden jej cel nie daje się przenieść
            if not ks <= dobre: zle |= ks & dobre
        if not zle: break
        dobre -= zle
    # układ siatki zależny od siatki, która jednak została w CSS
    if {k[0] for k in dobre if k[1] == "siatka" and zbuduj(k, siatki)} != siatki:
        siatki &= {k[0] for k in dobre if k[1] == "siatka"}
        dobre = {k for k in dobre if zbuduj(k, siatki) is not None}
    for k in dobre:
        s = po_id[k[0]]["settings"]
        for a, b in zbuduj(k, siatki).items():
            if a == "__globals__": s["__globals__"] = {**s.get("__globals__", {}), **b}
            else: s[a] = b
    for d, ks in dekl.values():
        if ks <= dobre: d[2] = False; licz["przeniesione"] += 1
    for i in siatki:
        s = po_id[i]["settings"]; s.pop("flex_gap", None); s.pop("flex_direction", None)
        s.setdefault("grid_gaps", {"unit": "px", "row": "0", "column": "0", "isLinked": True, "size": 0})
        kol = s.get("grid_columns_grid_tablet", s["grid_columns_grid"])
        s.setdefault("grid_columns_grid_tablet", kol); s.setdefault("grid_columns_grid_mobile", kol)

    for e in el:                      # telefon nie dziedziczy szerokości kontenera z większych ekranów
        s = e["settings"]
        if e["elType"] == "container" and "width" in s: s.setdefault("width_mobile", s.get("width_tablet", s["width"]))

    def zloz(r):
        d = ["%s:%s" % (p, v) for p, v, zost in r["dekl"] if zost]
        licz["zostalo"] += len(d)
        return "%s{%s}" % (r["nag"], ";".join(d)) if d else ""
    out = []
    for x in uklad:
        if isinstance(x, dict): out.append(zloz(x))
        elif isinstance(x[1], str): out.append("%s{%s}" % x)
        else:
            wn = [y for y in map(zloz, x[1]) if y]
            if wn: out.append("%s{%s}" % (x[0], "\n".join(wn)))
    for e in el: e.pop("_r"); e.pop("_k")
    korzen["settings"]["custom_css"] = "\n".join(y for y in out if y)
    if "-wsrodku" in korzen["settings"]["custom_css"]: raise SystemExit("nie przeniesiono środkowania: " + korzen["settings"].get("_title", ""))
