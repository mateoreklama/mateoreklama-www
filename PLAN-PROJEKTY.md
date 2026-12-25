# Plan: 21 stron projektów w nowym wyglądzie (dla Sonneta)

Przygotowane 25.12.2026 na Opusie. Mateo zaakceptował kierunek: kolor klienta, przewijany zrzut, telefon, czyli styl karty z `/realizacje/`. **Nie projektuj od nowa, nie rób wariantów do wyboru.** Zrób całość i oddaj link do podglądu.

## Cel
21 stron `/realizacja/...` z sekcją `pd-case` dostaje nową sekcję `pd-strona`. Stary układ był „masakrą”, bo każda strona była taka sama: mały zrzut w ramce i lista. Nowe mają wyglądać jak powiększona karta pracy, w trzech układach.

Bez zmian zostają: `/realizacje/` (poza punktem 6), strony Rajskie Manu, dr Irena Kopeć i Hair Studio (`pd-projekt`), adresy, `title`, `description`, `plik`, `rodzic`, sekcja `wl-kontakt` na końcu.

## Zasady
- Źródło treści: `projekt/strona.json`. Sekcje: `projekt/sekcje/<typ>.php|.css|.js` (`.js` generator ładuje tylko na stronach z tą sekcją). Nigdy ręcznie w `src/`.
- Bez `style=""`, skryptów inline i bibliotek (CSP). Kolory tylko w `@layer tokens` w `kierunki/wlacznik.css`.
- Fakty tylko z obecnych pól `opis`, `zakres`, `meta`, `lead` i z tego, co widać na zrzucie. Bez nowych liczb, lat, opinii i efektów („wzrosła sprzedaż”).
- Teksty krótko i rzeczowo, bez myślników w zdaniach, bez „nie tylko, ale także”. Na koniec skill `anthropic-skills:humanizer`.
- Pracuj na `main`: push odświeża podgląd na Vercel. **Nic na VPS, nie uruchamiaj `publikuj-vps.yml`.**

## Pułapki
1. Karta na `/realizacje/` (`pd-folia.php`) czyta z pierwszej sekcji tych stron pola `opis`, `meta`, `zakres`, `adres`. **Zostaw te klucze i ich format.** Zmieniasz `typ` i dodajesz nowe pola.
2. Nagłówek strony (`.nag`) leży na pierwszej sekcji. Na jasnym tle klienta logo i menu muszą być ciemne, na ciemnym jasne. Wzór: `body:has(.fl) .nag` w `pd-folia.css`. Pole `jasna` usuń, `pd-strona` go nie używa.
3. `pic()` bierze zdjęcia przygotowane przez `silnik/obrazy.py`. Wszystkie potrzebne już są, nowych nie rób.
4. Okno z własnym przewijaniem łapie palec na telefonie. Dlatego do 50rem szerokości `overflow:hidden` i ruch przez `transform`, a ręczne przewijanie w oknie tylko na komputerze.
5. W siatkach zawsze `minmax(0,1fr)`. Długie nazwy (MotorradCafe Die Kurve, SHUBI Custom Audio) sprawdź na 320 px.

## Krok 1. Dane w strona.json (skrypt Python, jednorazowy)
Dla każdego projektu z tabeli: `typ: "pd-strona"` oraz nowe pola `kolor` (hex z tej samej pracy w liście na `/realizacje/`), `nazwa` (z tabeli), `h1` (z tabeli), `uklad`, `kadry`, `nastepny`. Usuń `jasna`.

`h1` to dwie części: `["WoodWik", "sklep z meblami ze sklejki"]`. W HTML jeden `<h1>`: `<b>WoodWik</b><span>: sklep z meblami ze sklejki</span>` (dwukropek ukryj wizualnie, ma zostać dla czytników i Google).

Kolejność w tabeli = kolejność „następny projekt”. Ostatni prowadzi do pierwszego.

| # | klucz | nazwa | druga część H1 | układ |
|-|-|-|-|-|
| 1 | r-woodwik-pl | WoodWik | sklep z meblami ze sklejki | dol |
| 2 | r-polepodnamiotem-pl | Pole pod Namiotem | strona miejsca na wesela i eventy | bok |
| 3 | r-mediprotect-pl | Medi-Protect | strona firmy ratownictwa medycznego | telefony |
| 4 | r-greggarden-pl | Greg Garden | strona firmy ogrodniczej | dol |
| 5 | r-vorster-pl | Vorster | strona producenta maszyn | bok |
| 6 | r-alkazar-pl | Alkazar | strona producenta okiennic | telefony |
| 7 | r-bireta-pl | Bireta | strona biura tłumaczeń | bok |
| 8 | r-puravida-com-pl | Pura Vida | strona biura podróży | dol |
| 9 | r-urbanparty-pl | Urban Party | sklep z cateringiem | telefony |
| 10 | r-shubi-pl | SHUBI Custom Audio | sklep z kolumnami | bok |
| 11 | r-kliklab-pl | Klik & Lab | sklep fotograficzny | dol |
| 12 | r-panratownik-pl | Pan Ratownik | strona szkoleń pierwszej pomocy | telefony |
| 13 | r-fizjopelmedic-pl | Fizjopelmedic | strona gabinetu rehabilitacji | bok |
| 14 | r-meblujnawymiar-pl | Studio Mebel | strona producenta mebli na wymiar | dol |
| 15 | r-vdm-automation-com | VDM Automation | strona firmy z automatyką przemysłową | telefony |
| 16 | r-stacja-skoszewy-pl | Stacja Skoszewy | strona restauracji nad stawem | bok |
| 17 | r-motorradcafediekurve-de | MotorradCafe Die Kurve | niemiecka strona kawiarni | dol |
| 18 | r-autoszkolazolka-pl | Auto Szkoła Zolka | strona szkoły jazdy | telefony |
| 19 | r-damac-info-pl | Damac | strona firmy budowlanej | bok |
| 20 | r-dobreopryski-pl | Dobre Opryski | strona firmy dezynsekcyjnej | telefony |
| 21 | r-taniej-auto | Taniej Auto | oklejona witryna, szyld i logo 3D | foto |

**Zdjęcia.** Zwykle `desk` = `r-…-d` (1200×2200) i `mob` = `m1`–`m3` (600×1300, Stacja Skoszewy tylko 2). **Wyjątek: Alkazar, Bireta i VDM** mają pole `zdjecia`, ale to też zrzuty: ustaw `desk` = `r-…-f1` (1200×1200) i `mob` = `f2`, `f3`, `f4` (780×1200). Taniej Auto ma dwa prawdziwe zdjęcia 1200×1200 (`f1`, `f2`), bez okna przeglądarki i telefonów.

**`kadry`**: 2 na projekt, `{"y": 0-100, "h2": "...", "tekst": "..."}`. To zbliżenia dwóch ciekawych miejsc zrzutu `desk`. Obejrzyj każdy zrzut (`projekt/zdjecia/<desk>.jpg`), wybierz fragmenty, które dobrze wyglądają i zgadzają się z punktem z `zakres`, a `y` podaj jako `object-position` w procentach. H2 do 6 słów, tekst 1–2 zdania. Omijaj fragmenty puste, z banerem cookies i te z góry, które widać już w hero. Zrzut bez dwóch dobrych fragmentów: jeden kadr. Taniej Auto: bez `kadry`.

## Krok 2. Barwy (kierunki/wlacznik.css)
Jedna klasa `.kl-<klucz bez r->` na projekt w `@layer tokens`, obok istniejących `.kl-rajskie`, `.kl-kopec`, `.kl-hair`:
- `--t` kolor klienta, `--i` ciemny lub jasny tekst (funkcja `fol_tusz()` z `pd-folia.php`; przenieś ją do `silnik/lib.php` i użyj w obu miejscach),
- `--t2: color-mix(in oklch, <kolor> 38%, oklch(18% .01 260))`, `--i2: oklch(97% .01 90)`,
- `--t3: color-mix(in oklch, <kolor> 11%, oklch(98% .006 90))`, `--i3: oklch(22% .012 264)`.

Klasy wygeneruj skryptem i wklej do CSS. Kontrast sprawdza axe. Gdy kolor klienta nie daje 4,5:1 z żadnym tekstem, zmień jego jasność o kilka procent (tu i w liście na `/realizacje/`, żeby były takie same).

## Krok 3. Sekcja `pd-strona` (php + css + js)
Każda strona to 5 bloków. Całość ma mieścić się w ok. 5–6 ekranach laptopa.

**1. Hero, 100svh, tło `--t`.** Okruszki, H1 (nazwa ogromna: `clamp(2.6rem,7vw,7.5rem)`, druga część ok. 1.6rem pod nią), `lead`, przycisk „Otwórz stronę” (tylko gdy jest `adres`) i link „Wszystkie realizacje”.
- `bok`: tekst po lewej (5fr), po prawej (7fr) okno ze zrzutem, które wychodzi poza dolną krawędź hero, a na nim telefon `m1`. Dokładnie jak `.kp-m` i `.kp-e` w `pd-folia.css`.
- `dol`: tekst u góry w jednym rzędzie (nazwa po lewej, lead i przycisk po prawej), pod nim okno na całą szerokość strony minus `--bok`, do dolnej krawędzi ekranu (min. 55svh).
- `telefony`: tekst po lewej, po prawej 3 duże telefony (przy 2 zrzutach dwa) na różnej wysokości, środkowy najwyżej, każdy ucięty dolną krawędzią hero.
- `foto` (Taniej Auto): zdjęcie `f1` na prawej połowie bez marginesów, na całą wysokość.
- Telefon (do 50rem): tekst u góry, pod nim okno lub telefony, wysokość `auto`, zrzut min. 52svh. W układzie `telefony` pokaż dwa.

**2. Opis, tło `--t3`.** Pierwsze zdanie `opis[0]` duże (font nagłówkowy, `clamp(1.7rem,3.2vw,3.2rem)`, to jest `<h2>`), reszta opisu zwykłym tekstem, obok `meta` jako `<dl>`.

**3. Kadry, tło `--t2`.** Dwa zbliżenia na przemian: obraz 7fr dochodzi do krawędzi ekranu, tekst 5fr. Obraz to `pic(desk)` z `aspect-ratio:16/10; object-fit:cover`. Pozycję z `y` daj klasą (`.ky-0`, `.ky-5` … `.ky-100` co 5), bo `style=""` jest zabronione. Taniej Auto: zdjęcie `f2` i opis logo 3D.

**4. Telefony i zakres, tło `--t`.** W układach `bok` i `dol`: po lewej dwa telefony (`m2`, `m3`), po prawej „Zakres prac” (`<h2>` + lista z `zakres`, cienkie linie). W układzie `telefony` i `foto`: sam zakres w dwóch kolumnach, bez powtarzania telefonów.

**5. Następny projekt.** Skopiuj blok `.pj-n` z `pd-projekt` (tło i zdjęcie następnego projektu).

**Ruch (`pd-strona.js`, do ok. 40 linii):** zrzuty w oknie i w telefonach same powoli przesuwają się w dół, gdy są na ekranie (IntersectionObserver), ok. 45 px/s, na końcu pauza 1,5 s i powrót. Na komputerze zatrzymuje je kółko, wskaźnik lub klawiatura i wtedy okno przewija się ręcznie. Wzór: funkcja `karta()` w `pd-folia.js`. Start 1,2 s po wczytaniu. Przy `prefers-reduced-motion` i bez JS nic się nie rusza, a okno na komputerze można przewijać. Okno przewijane ręcznie ma `tabindex="0"`, `role="region"` i `aria-label`. Do tego wjazd okna z dołu i `animation-timeline: view()` dla kadrów, jak w `pd-projekt.css`.

## Krok 4. Kolejność pracy
1. Sekcja i dane dla trzech stron: WoodWik (`dol`), Pole pod Namiotem (`bok`), Medi-Protect (`telefony`). Obejrzyj zrzuty 1440 i 390, popraw.
2. Ocena wyglądu przez jednego podagenta `model: "opus"`: dostaje plansze zrzutów i ten plik, zwraca najwyżej 8 poprawek. Jedna runda.
3. Pozostałe 18 stron. Obejrzyj każdą na 1440 i 390.
4. Gdy nic nie używa `pd-case`, usuń `pd-case.php` i `.css`.
5. `pd-folia.php`: dla Alkazar, Birety i VDM karta ma pokazywać `strona` i `tel` (dziś szuka tylko `-d` i `-m1`). Bierz je z pól `desk` i `mob[0]` pierwszej sekcji projektu.
6. Kontrole, wpis w dzienniku `PROJEKT.md`, commit, push, sprawdzenie podglądu, link dla Mateo.

## Kontrole (wszystko na zero)
```bash
php silnik/build.php && python3 tools/check_site.py src
python3 tools/podglad.py /tmp/a.jpg 1440 900 /realizacja/sklep-internetowy-woodwik-pl/ /realizacja/strona-internetowa-polepodnamiotem-pl/
python3 tools/podglad.py /tmp/b.jpg 390 844 /realizacja/sklep-internetowy-woodwik-pl/ /realizacja/strona-internetowa-polepodnamiotem-pl/
mkdir -p /tmp/tools && (cd /tmp/tools && npm i axe-core html-validate lighthouse)
/tmp/tools/node_modules/.bin/html-validate 'src/**/*.html'
python3 tools/axe_and_shots.py src /tmp/shots /tmp/tools/node_modules/axe-core/axe.min.js
```
- Brak przewijania w poziomie na 1440, 1366, 390 i 320 px (`tools/podglad.py` wypisuje „poziomo”, ma być 0 lub mniej).
- Lighthouse mobile na 3 stronach (po jednej z układu), mediana z 3 pomiarów: wydajność min. 95, dostępność 100, CLS 0. Zrzut w hero ładuj od razu, resztę `lazy`. `CHROME_PATH` = Chromium z Playwrighta (`/opt/pw-browsers/...`).
- `/realizacje/`: karty WoodWik i Alkazar otwierają się i mają opis, zakres i oba przyciski.

## Gotowe, gdy
- 21 stron ma nowy wygląd, sąsiednie projekty mają różne układy, nagłówek jest czytelny na każdym tle.
- Podgląd: https://mateoreklama-nowa-mateoreklamaldz.vercel.app/realizacje/ (odśwież i sprawdź 3 strony projektów).
- Mateo dostaje krótką odpowiedź po polsku z klikalnymi linkami do 3 przykładów i lista rzeczy, których brakuje. Potem stop.

## Poza zakresem
Strona główna (blok realizacji), folia i stół, teksty pozostałych podstron, publikacja na VPS.
