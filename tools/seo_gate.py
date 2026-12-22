#!/usr/bin/env python3
"""Bramka SEO tekstów zgodna z testami Rank Math (etap 2 i ponownie przed oddaniem mockupu).

Użycie: python seo_gate.py teksty.json

Format: {"strony": [ {...}, ... ]}. Pola jednej strony:
  nazwa, slug, url (opcjonalnie pełny adres), fraza_glowna,
  frazy_wspierajace[] (do 4), title, description, h1,
  h2[] (wszystkie nagłówki H2-H4 z treści),
  tresc  (cały tekst strony w markdown: `# H1`, lead, `## H2`, `### H3`, akapity; bez pól SEO i bez
          przedrostków typu „H1:”; pola h1 i h2 muszą zgadzać się z tymi nagłówkami, bramka to sprawdza),
  alty[] (teksty alt obrazków), obrazki (liczba obrazków/wideo w treści),
  linki_wewnetrzne (liczba LUB lista [{"kotwica": "...", "cel": "/oferta/"}] = mapa linkowania),
  linki_zewnetrzne [{"url": "...", "nofollow": false}],
  faq (opcjonalnie) [{"q": "pytanie", "a": "odpowiedź"}] (sprawdzane: 6 par, krótkie pierwsze zdanie)

Testy odpowiadają oficjalnej liście Rank Math (Basic SEO, Additional, Title Readability,
Content Readability). Dopasowanie frazy jest dosłowne (cała fraza, bez odmian), bo Rank Math
nie rozpoznaje polskiej fleksji. Wynik: ✅ zdane, ⚠ do poprawy lub poza zielonym zakresem,
❌ błąd. Kod wyjścia 1, gdy jest choć jeden ❌.
Testów, których nie da się sprawdzić dla polskiego (sentiment, power word), skrypt nie
udaje: wypisuje je jako "nie sprawdzane".
"""
import json, re, sys, unicodedata

OK, WARN, ERR, INFO = "✅", "⚠", "❌", "ℹ"


def deaccent(s):
    s = s.replace("ł", "l").replace("Ł", "L")
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", deaccent(s).lower()).strip("-")


def plain(md):
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", md)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"^\s*\|.*\|\s*$", " ", t, flags=re.M)
    t = re.sub(r"^\s*[-*]{3,}\s*$", " ", t, flags=re.M)
    t = re.sub(r"[#*_>`]", " ", t)
    return t


def words(text):
    return [w for w in re.split(r"\s+", text) if re.search(r"\w", w)]


def pierwszy_akapit(md):
    for blok in re.split(r"\n\s*\n", md):
        b = blok.strip()
        if b and not b.startswith("#"):
            return plain(b)
    return ""


def count(phrase, text):
    p = re.escape(phrase.lower()).replace(r"\ ", r"\s+")
    return len(re.findall(r"(?<!\w)" + p + r"(?!\w)", text.lower()))


def sprawdz(st):
    r = []  # (status, grupa, tekst)
    add = lambda s, g, t: r.append((s, g, t))
    f = st["fraza_glowna"].strip()
    fl = f.lower()
    body_md = st.get("tresc", "")
    body = plain(body_md)
    w = words(body)
    n = len(w)

    # --- Basic SEO
    title = st["title"]
    add(OK if fl in st["h1"].lower() else ERR, "Basic", "fraza w H1")
    add(OK if fl in title.lower() else ERR, "Basic", f"fraza w SEO title ({len(title)} zn.)")
    if len(title) > 60:
        add(ERR, "Basic", f"title {len(title)} zn. (limit wyświetlania 60)")
    desc = st["description"]
    add(OK if fl in desc.lower() else ERR, "Basic", f"fraza w meta description ({len(desc)} zn.)")
    if not 140 <= len(desc) <= 160:
        add(ERR, "Basic", f"description {len(desc)} zn. (cel 140-160)")
    slug = st.get("slug", "")
    sl = slugify(f)
    if slug in ("", "/"):
        add(INFO, "Basic", "strona główna: fraza w URL nie dotyczy (adres to sama domena)")
    else:
        add(OK if sl in slug.strip("/") else ERR, "Basic", f"fraza w URL (slug '{slug}', oczekiwane '{sl}')")
    if not body:
        add(ERR, "Basic", "brak pola 'tresc': nie da się policzyć gęstości, długości ani pierwszych 10%")
        return r
    cut = max(int(n * 0.10), 1) if n >= 300 else min(300, n)
    start = " ".join(w[:cut])
    add(OK if count(f, start) else ERR, "Basic", f"fraza w pierwszych 10% treści (pierwsze {cut} słów)")
    occ = count(f, body)
    add(OK if occ else ERR, "Basic", f"fraza w treści ({occ}x)")
    akapit = pierwszy_akapit(body_md)
    add(OK if count(f, akapit) else ERR, "Basic", "fraza w pierwszym akapicie (leadzie) pod H1")
    if n >= 600:
        add(OK, "Basic", f"długość treści {n} słów (>=600)")
    elif n >= 300:
        add(WARN, "Basic", f"długość treści {n} słów: poniżej 600 test Rank Math nie przechodzi")
    else:
        add(ERR, "Basic", f"długość treści {n} słów (<300)")

    # --- Additional
    h2 = st.get("h2", [])
    add(OK if any(fl in h.lower() for h in h2) else ERR, "Additional",
        "pełna fraza w co najmniej jednym nagłówku H2-H4")
    alty = st.get("alty", [])
    add(OK if any(fl in a.lower() for a in alty) else ERR, "Additional", "fraza w alcie obrazka")
    # Rank Math liczy gęstość z frazy głównej i wspierających razem (pełne punkty 1,0-1,5%,
    # ostrzeżenie >2,5%). Sama fraza główna: cel 0,6-1,0%, reszta z wspierających (bez upychania).
    dens = occ / n * 100 if n else 0
    occ_all = occ + sum(count(fw, body) for fw in st.get("frazy_wspierajace", []))
    dens_all = occ_all / n * 100 if n else 0
    if dens < 0.5:
        s = ERR
    elif dens > 2.5:
        s = ERR
    elif 0.6 <= dens <= 1.0:
        s = OK
    else:
        s = WARN
    add(s, "Additional", f"gęstość frazy głównej {dens:.2f}% ({occ}/{n}); cel 0,6-1,0%, poniżej 0,5% lub powyżej 2,5% błąd")
    s = OK if 1.0 <= dens_all <= 1.5 else (ERR if dens_all > 2.5 else WARN)
    add(s, "Additional", f"gęstość łączna z wspierającymi {dens_all:.2f}% ({occ_all}/{n}); test Rank Math: pełne punkty 1,0-1,5%, ostrzeżenie powyżej 2,5%")
    if st.get("url"):
        add(OK if len(st["url"]) <= 75 else ERR, "Additional", f"długość URL {len(st['url'])} zn. (<=75)")
    else:
        add(INFO, "Additional", f"URL nie podany; slug ma {len(slug)} zn. (cały adres z domeną max 75)")
    ext = st.get("linki_zewnetrzne", [])
    wiz = " (dla firmy lokalnej: link do jej wizytówki Google lub mapy dojazdu)"
    add(OK if ext else WARN, "Additional", f"link zewnętrzny ({len(ext)})" + ("" if ext else wiz))
    if ext:
        add(OK if any(not l.get("nofollow") for l in ext) else WARN, "Additional", "link zewnętrzny dofollow")
    wew = st.get("linki_wewnetrzne", 0)
    if isinstance(wew, list):
        mapa = "; ".join(f"{x.get('kotwica', '?')} -> {x.get('cel', '?')}" for x in wew)
        wew = len(wew)
        add(INFO, "Additional", f"mapa linkowania: {mapa}")
    add(OK if wew >= 1 else ERR, "Additional", f"link wewnętrzny ({wew})")

    # --- Title readability
    pos = fl in title.lower() and title.lower().index(fl) <= len(title) / 2
    add(OK if pos else WARN, "Title", "fraza w pierwszej połowie SEO title")
    add(OK if re.search(r"\d", title) else WARN, "Title", "liczba w tytule (np. rok założenia)")
    add(INFO, "Title", "sentiment i power word: listy Rank Math nie obejmują polskiego, nie sprawdzane")

    # --- Content readability
    akapity = [p for p in re.split(r"\n\s*\n", body) if p.strip()]
    dlugi = [len(words(p)) for p in akapity if len(words(p)) > 120]
    add(OK if not dlugi else ERR, "Readability", "akapity do 120 słów" + (f" (za długie: {dlugi})" if dlugi else ""))
    ob = st.get("obrazki", 0)
    add(OK if ob >= 4 else (WARN if ob >= 1 else ERR), "Readability",
        f"obrazki/wideo w treści: {ob} (1 zalicza, 4+ pełne punkty)")
    add(INFO, "Readability", "spis treści: pomijany na stronach usługowych")

    # --- Spójność pól z treścią (jedno źródło: pola h1/h2 muszą zgadzać się z nagłówkami w `tresc`)
    nz = lambda t: re.sub(r"\s+", " ", re.sub(r"[*_`]", "", re.sub(r"^H[1-6]:\s*", "", t.strip()))).strip().lower()
    nag = re.findall(r"^(#{1,6})\s+(.+?)\s*$", body_md, flags=re.M)
    if nag:
        h1t = [nz(t) for lv, t in nag if len(lv) == 1]
        subt = [nz(t) for lv, t in nag if len(lv) > 1]
        if h1t and nz(st["h1"]) not in h1t:
            add(WARN, "Spójność", f"pole h1 różni się od nagłówka # w tresc ('{h1t[0][:50]}')")
        for h in h2:
            if nz(h) not in subt:
                add(WARN, "Spójność", f"nagłówek z pola h2 nie występuje w tresc: '{h[:50]}'")
        for t in subt:
            if t not in [nz(h) for h in h2]:
                add(WARN, "Spójność", f"nagłówek z tresc nie jest w polu h2: '{t[:50]}'")
        if not any(x[1] == "Spójność" for x in r):
            add(OK, "Spójność", "pola h1 i h2 zgodne z nagłówkami w tresc")
    else:
        add(INFO, "Spójność", "tresc bez nagłówków markdown (#, ##): zgodności pól h1/h2 nie sprawdzono")

    # --- FAQ (opcjonalne pole faq: [{"q": "...", "a": "..."}]); Google nie pokazuje wyników FAQ od 7.05.2026,
    # FAQ jest dla ludzi i asystentów AI; zawsze 6 par, pierwsze zdanie odpowiedzi odpowiada wprost.
    faq = st.get("faq")
    if faq is not None:
        add(OK if len(faq) == 6 else ERR, "FAQ", f"liczba pytań FAQ: {len(faq)} (wymagane 6)")
        dlugie = [i + 1 for i, x in enumerate(faq) if len(words(re.split(r"(?<=[.!?])\s", x.get("a", "").strip())[0])) > 35]
        add(OK if not dlugie else WARN, "FAQ", "pierwsze zdanie odpowiedzi do 35 słów" + (f" (za długie w pytaniach: {dlugie})" if dlugie else ""))
    else:
        add(INFO, "FAQ", "pole faq nie podane: liczby pytań (6) nie sprawdzono")

    # --- Frazy wspierające (Rank Math testuje je słabiej: treść, nagłówek, gęstość)
    for fw in st.get("frazy_wspierajace", []):
        c = count(fw, body)
        inh = any(fw.lower() in h.lower() for h in h2 + [st["h1"]])
        d = c / n * 100 if n else 0
        add(OK if c else ERR, "Frazy wsp.", f"'{fw}' w treści ({c}x, {d:.2f}%)")
        add(OK if inh else WARN, "Frazy wsp.", f"'{fw}' w nagłówku")
    return r


def main():
    d = json.load(open(sys.argv[1], encoding="utf-8"))
    strony = d["strony"] if isinstance(d, dict) and "strony" in d else (d if isinstance(d, list) else [d])
    bledy = 0
    frazy = {}
    for st in strony:
        nazwa = st.get("nazwa", st.get("slug", "?"))
        wyniki = sprawdz(st)
        frazy.setdefault(st["fraza_glowna"].strip().lower(), []).append(nazwa)
        e = sum(1 for x in wyniki if x[0] == ERR)
        w = sum(1 for x in wyniki if x[0] == WARN)
        print(f"\n[{nazwa}] fraza: {st['fraza_glowna']}  | ❌ {e}  ⚠ {w}")
        g = None
        for s, grp, t in wyniki:
            if grp != g:
                print(f"  {grp}"); g = grp
            print(f"    {s} {t}")
        bledy += e
    lista = list(frazy)
    for f, n in frazy.items():
        if len(n) > 1:
            print(f"\n❌ ta sama fraza główna '{f}' na stronach: {', '.join(n)} (test unikalności Rank Math, kanibalizacja)")
            bledy += 1
    for i, a in enumerate(lista):
        for b in lista[i + 1:]:
            if a in b or b in a:
                print(f"\n⚠ fraza '{a}' zawiera się we frazie '{b}': strony mogą się kanibalizować")
    print("\nWYNIK:", "OK (zero ❌)" if not bledy else f"{bledy} błędów (❌)")
    sys.exit(1 if bledy else 0)


if __name__ == "__main__":
    main()
