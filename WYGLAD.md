# Standard wyglądu stron MATEOREKLAMA

Ten plik ma trzy rodzaje zasad (porządek od 2026-12-13):
1. **Twarde (zawsze, bez wyjątków):** WCAG 2.2 AA, CSP i brak obcych domen, PageSpeed, `prefers-reduced-motion`, SEO, brak zmyślonych treści. Oznaczone w tekście **[T]**.
2. **Jakość (domyślne, łamiesz świadomie):** reguły anty-szablonowe (bez eyebrow, bez trzech jednakowych kart, linki bez podkreśleń). Odstępstwo zapisujesz w `PROJEKT.md` → „Odstępstwa od WYGLAD.md”.
3. **Ustawiane przez kierunek (każdy projekt inaczej, bez wpisu o odstępstwie):** szerokość kontenera, odstępy sekcji, skala nagłówków, rytm teł, wyrównanie, kształty, hover, stopka. Oznaczone **[K]**. Liczby przy nich to tylko zakres startowy, nie norma; wartości wpisujesz w tokenach `kierunki/<nazwa>.css`. Dwie kolejne strony nie mogą mieć tych samych ustawień [K] (sekcja 13).

Kod bazowy: `baza/baza.css`. Kierunek (kolory, fonty, kształty, rytm): `kierunki/<nazwa>.css`. Sekcje: `sekcje/<id>.php` + `sekcje/<id>.css`.
Zasada nadrzędna: strona ma wyglądać jak zaprojektowana dla tej branży, nie jak szablon. Gdy reguła tu i pomysł z inspiracji się kłócą, wygrywa czytelność i kontrast, potem inspiracja.

## 1. Linki
- **Linki nie są podkreślone** w menu, stopce, okruszkach, kartach, przyciskach, numerach telefonu i nazwach. Sygnałem jest kolor, waga, strzałka lub kształt, a na hover zmiana koloru albo rysowana linia (`background-size`, nie `text-decoration`).
- **Wyjątek: link w środku akapitu** (`.prose a`, `p a:not([class])`). WCAG 1.4.1 wymaga, żeby nie różnił się samym kolorem, więc ma cienką linię 1px w kolorze tekstu z przezroczystością 40%, offset 0,25em, a na hover linię pełną. Nigdy grubej kolorowej kreski.
- Wszystkie linki mają `:focus-visible` (obrys 2–3 px w kolorze kontrastowym do tła sekcji, offset 3 px).
- Telefon: `<a href="tel:">` z numerem w `.nowrap`, bez podkreślenia, krój nagłówkowy.

## 2. Typografia
- Dwa kroje: nagłówkowy z charakterem (z `biblioteka/fonty/` albo dowolny OFL przez `tools/dodaj_font.sh`) i tekstowy; tekstowy grotesk jest domyślny, szeryf lub mono gdy brief tego chce. Kroje display z charakterem (szerokie, wąskie, o wysokim kontraście) dozwolone **tylko w dużych nagłówkach** (decyzja Mateo 2026-12-21); tekst zawsze w spokojnym kroju, polskie znaki sprawdzone.
- Tekst 17–18 px, interlinia 1,6, wiersz 55–68 znaków (`max-width: 62ch`). Nic poniżej 14 px poza notkami prawnymi.
- **[K] Skala** w tokenach `--h1`, `--h2`: punkt wyjścia H1 `clamp(2.6rem, 6vw, 5.5rem)`, H2 `clamp(1.9rem, 3.6vw, 3.25rem)`, H3 1,25–1,5 rem. Kierunek może iść w skrajność: ogromny H1 do ok. 9 rem przy stylu przemysłowym, spokojny H1 ok. 3,5 rem przy edytorialnym, nagłówki w szeryfie; wąski krój (condensed) tylko w dużych nagłówkach branż technicznych (warsztat, budowlanka, przemysł, B2B techniczne), tekst zawsze w kroju o normalnej szerokości, sprawdzenie na zrzucie 390 px (decyzja Mateo 2026-12-20). Kroje rozciągnięte i ozdobne zakazane. Interlinia nagłówków 1,0–1,1 (przy wersalikach do 0,9), `letter-spacing` ujemny tylko w dużych rozmiarach, `text-wrap: balance`.
- **Chwyty nagłówkowe (od 2026-12-21, decyzja Mateo):** każda strona wybiera z tezy 1–2 chwyty i powtarza je w min. 3 sekcjach: mieszanie krojów (`*słowo*` → `--f-akcent`, np. szeryfowa kursywa w grotesku), zdjęcie w zdaniu (`[[foto:nazwa]]`), ręcznie rysowane podkreślenie (`_słowo_`), obrys lub ogromna cyfra lub litera w tle (`.e-obrys`, `.e-tlo-znak`, tylko dekoracja), krótka etykieta nad nagłówkiem (`.e-etykieta`, zwykłe litery, bez rozstrzelonych wersalików). Znaczniki obsługuje `hn()` w `silnik/lib.php`, style `baza/efekty.css`. Chwyt bez tezy („bo ładnie”) = odrzucasz.
- Liczby (ceny, godziny, numery kroków): `font-variant-numeric: tabular-nums`.

## 3. Rytm i siatka
- **[K] Kontener** w tokenie `--max`: od ok. 64 rem (edytorialny, wąska kolumna) do ok. 90 rem (siatka przemysłowa, galerie); odstęp boczny `clamp(1rem, 4vw, 2.5rem)`. Na 1920 rosną marginesy, nie treść.
- **[K] Odstęp sekcji** w tokenie `--sekcja`: od `clamp(3rem, 6vw, 5rem)` (gęsto, dużo danych) do `clamp(6rem, 12vw, 10rem)` (spokojnie, dużo powietrza). W sekcji: nagłówek → treść 2–3 rem, akapit → akapit 1 rem.
- Każda sekcja mieści się w ekranie 1440×900. Za długą dzielimy. **Wyjątek: 1–2 „momenty” na stronę** (decyzja Mateo 2026-12-21): przypięta sekcja z przewijaniem (`sticky` + `animation-timeline`), ogromny kadr na więcej niż ekran, sekcje nachodzące na siebie. Moment ma rolę w tezie i jest zapisany w `PROJEKT.md` → „Momenty”.
- **[K] Rytm teł**, wybierz jeden i wpisz w `PROJEKT.md`:
  - naprzemienny (jasna, kolor, ciemna; nigdy trzy jasne pod rząd, kolorowa lub ciemna najwyżej co trzecia);
  - jedno tło z liniami podziału 1 px (edytorialny, przemysłowy);
  - cała strona ciemna z jednym jasnym akcentem;
  - bloki koloru marki o różnej wysokości;
  - zdjęcia na pełną szerokość jako przerywniki zamiast kolorowych teł.
- **[K] Wyrównanie**: domyślnie do lewej, wyśrodkowane najwyżej dwie sekcje. Kierunek może wybrać układ asymetryczny (tekst przesunięty na kolumny 5–12) albo symetryczny, gdy wynika z branży (np. restauracja fine dining). Akapity zawsze do lewej [T: czytelność].

## 4. Kompozycja
- **Strona główna projektowana od zera** (decyzja Mateo 2026-12-21): jej sekcje piszesz w `projekt/sekcje/<id>.php|css` (generator bierze je przed biblioteką), składając mechaniki z `baza/efekty.css` i `biblioteka/efekty.md`. Biblioteka `sekcje/` służy podstronom (FAQ, kontakt, cennik, polityka). 6–8 sekcji, nigdy ta sama kompozycja dwa razy pod rząd; min. jedna sekcja wchodzi na poprzednią (`.e-przelam`) albo wychodzi poza kontener. Udana sekcja wraca do `sekcje/` pod neutralną nazwą.
- **Tekst:** hero i 3 pierwsze sekcje najwyżej ok. 40 słów każda; dłuższy tekst SEO niżej (o firmie, FAQ, rozwijane opisy). Liczba słów strony się nie zmienia.
- **Grafiki:** tylko kształty i faktury z CSS/SVG (`.e-ziarno`, `.e-siatka`, `.e-luk`, `.e-fala`, linie i wzory z tezy), min. 2 na stronę głównej; bez grafik ze stocku i AI (decyzja Mateo 2026-12-21).
- **Warstwa detalu (od 2026-12-21, obowiązkowa):** strona to nie tylko zdjęcie i tekst. Kierunek wybiera **styl ikon Phosphor** (`strona.json` → `ikony.styl`: thin, light, regular, bold, fill, duotone; inny niż w poprzednim projekcie) i używa ikon w min. 3 miejscach o różnej roli: listy i zasady (trzeci element krotki), karty (`ikona`), kontakt i stopka, menu usług (`uslugi[].ikona`), FAQ, przyciski ze strzałką. Ikony z branży (np. `scissors`, `hair-dryer`, `tooth`, `paint-roller`, `bowl-food`), nie same `check` i `star`. Do tego 1–2 motywy dekoracyjne wynikające z tezy i zrobione w CSS/SVG (linie wymiarowe, perforacja biletu, ścieg, pieczątka, faktura z gradientów, numeracja z charakterem), wracające w min. 3 sekcjach. Nadal bez rysowanych ludzi, dłoni i zwierząt i bez grafik generowanych (decyzja Mateo 2026-12-21: bez Firefly).
- **Elementy interfejsu z kierunku:** nagłówek strony (układ menu, położenie logo i przycisku), przyciski, pola formularza, karty i FAQ mają własny wygląd w kierunku, a nie domyślny z `baza/`. Domyślny nagłówek „logo po lewej, 4 linki, przycisk po prawej” jest dozwolony najwyżej co drugi projekt.
- Zakazane jako domyślne: trzy jednakowe karty z ikoną, nagłówek–akapit–przycisk wyśrodkowany w każdej sekcji, karta w karcie, hero z tłem gradientowym bez zdjęcia.
- Każda strona ma **podpis**: jeden element, który się zapamiętuje (np. przymierzalnia na prawdziwym zdjęciu, gigantyczny numer, zdjęcie w nietypowym kadrze, wachlarz próbników). Zapisany w `projekt/strona.json` jako `podpis`.
- Podstrony mają własne kompozycje (nagłówek podstrony z obrazem lub numerem, inne sekcje niż strona główna).

## 5. Zdjęcia
- Na stronie głównej min. 5 różnych zdjęć, żadne nie powtarza się. Kadry różne: zbliżenie, szeroki, detal, ludzie.
- Kształty z kierunku (łuk, zaokrąglenie z jednym ostrym rogiem, koło), max 2 kształty na stronę.
- Bez podpisów pod zdjęciami. Alt opisowy, jeden z frazą SEO.
- Tylko WebP (od 2026-12-21, jakość 80), wspólna obróbka w `silnik/obrazy.py` (`strona.json` → `obrobka`: ciepło, kontrast, nasycenie, duotone), ziarno w CSS; `srcset`, `width/height`, hero `fetchpriority="high"`, reszta `loading="lazy"`.

## 6. Przyciski i stany
- Jeden styl głównego przycisku na stronie, drugi jako obrys. Wysokość min. 48 px (44 px w nagłówku), pigułka albo kształt z kierunku.
- Stany: spoczynek, hover (kolor), active (przesunięcie 1 px), focus-visible, disabled. Przejścia 150–250 ms, tylko `transform`, `opacity`, `background-color`, `color`, `background-size`.
- Na ciemnym i kolorowym tle przycisk ma własne kolory z tokenów (`--btn-bg`, `--btn-ink`), nie dziedziczy z jasnego.

## 7. Ruch
- Hero wjeżdża raz przy wczytaniu (tylko `transform`, LCP bez zmiany przezroczystości).
- Stała baza ruchu na każdej stronie (`baza/ruch.css`, decyzja Mateo 2026-12-20): hero raz po wczytaniu, wjazd przy przewijaniu (nagłówki sekcji i klasy `.r-wjazd`, `.r-grupa`, `.r-para`), hover. Resztę ruchu dobiera kierunek pod branżę, bez minimum i bez limitu ilości (decyzja 2026-11-28); najwyżej 1 mocny efekt naraz w kadrze. Każdy w `@supports` (np. `animation-timeline: view()`, `animation-trigger`), pod `prefers-reduced-motion: no-preference`, z działającym stanem bez animacji. Tekstu i kart nie animujemy przezroczystością (kontrast w axe); `opacity` tylko na ikonach i dekoracjach.
- Spokojne pętle (pasek haseł, dekoracje) dozwolone: pauza na `:hover`/`:focus-within`, bez pętli na elementach z tekstem do czytania, wyłączone przy reduced motion.
- Hover kart: uniesienie 2–4 px albo zmiana tła, nie powiększanie samego zdjęcia w kółko.
- **Pełne wejścia dozwolone** (od 2026-12-21): przezroczystość + ruch, odsłanianie zdjęć maską (`.e-odslon`), słowa w zdaniu (`.e-slowa`), sekwencja hero (`.e-sekwencja`), stos kart (`.e-stos`), sekcja poziomo (`.e-poziomo`), podgląd zdjęcia przy kursorze (`.e-podglad`), przycisk przyciągany (`.e-magnes`). axe bada stan końcowy przy `prefers-reduced-motion: reduce` (`tools/axe_and_shots.py`). Strona główna: min. 5 różnych efektów.
- **GSAP + Lenis** (`"premium": true`) standardem we wzorach demo i stronach rozbudowanych; wizytówka i landing na CSS (decyzja Mateo 2026-12-21).
- Hallmark pilnuje tylko twardych zasad (kontrast, prawda treści, dostępność ruchu); emil-motion i Impeccable poprawiają timing i jakość, nie usuwają efektów; usunięcie tylko po zgodzie Mateo.
- Po zmianach ruchu: Lighthouse mobile 3 pomiary (mediana) nie gorszy niż przed zmianą, cel 100.

## 8. Kolor
- Tokeny tylko w `kierunki/<nazwa>.css`: `--c-bg`, `--c-surface`, `--c-ink`, `--c-ink-soft`, `--c-brand`, `--c-brand-ink`, `--c-dark`, `--c-dark-ink`, `--c-accent`, `--c-accent-ink`, `--c-line`, `--c-focus`.
- Jeden kolor dominuje, akcent na max 10% powierzchni. **Wyjątek: jedna sekcja albo jeden duży element na stronę w pełnym, nasyconym kolorze marki** (decyzja Mateo 2026-12-21; zwykle sekcja z podpisem strony), nadal bez neonów; poza nią duże płaszczyzny stonowane. Kontrast par sprawdza `tools/check_site.py`.
- Bez fioletowo-niebieskich gradientów, bez neonów, bez czystej czerni `#000` na dużych płaszczyznach (użyj ciemnego tonu marki).

## 9. Kontrola przed pokazaniem
1. `php silnik/build.php` → `python3 tools/check_site.py src` → `npx html-validate src/*.html` → `python3 tools/axe_and_shots.py src shots <axe>` → `python3 tools/podobienstwo.py src/index.html`.
2. Obejrzyj zrzuty 1440 i 390 i odpowiedz na pytania: czy jest podpis? czy są 4 różne kompozycje? czy gdzieś zostało podkreślenie poza akapitem? czy to wygląda jak poprzedni projekt?
3. Impeccable: najpierw `bolder` (albo `overdrive`) na najsłabszych sekcjach, potem krytyka zrzutu strony głównej obok 1–2 „gwiazd przewodnich” z Awwwards; cel ≥ 34/40.

## 10. Lista kontrolna przed układem (przeniesiona z taste-skill, 2026-12-06)
- Jeden temat na ekran; sekcja ma 1–2 ekrany wysokości przy 1440×900, bez wystającego nagłówka następnej sekcji.
- Hero: nagłówek, jedno zdanie i jedna wypełniona akcja, widoczne bez przewijania przy 1280×800.
- Prawdziwe zdjęcia (klienta, od Mateo, darmowy Adobe Stock), bez podpisów pod zdjęciami.
- Równe lewe i prawe krawędzie treści.
- Mikroruch: każdy przycisk, link, karta z linkiem i zdjęcie z linkiem reaguje na hover i kliknięcie. **[K] Rodzaj reakcji wynika z kierunku**, np. spokojny: karta unosi się 2 px, zdjęcie przybliża 1,02–1,03; edytorialny: rysowana linia, zmiana koloru nagłówka karty; przemysłowy: odwrócenie kolorów karty, przesunięcie strzałki; miękki: strzałka w kółku przesuwa się po skosie. Nie powtarzaj zestawu hoverów z poprzedniego projektu.
- Lokalne usługi: telefon w hero, w nagłówku, w sekcji końcowej i w stopce. **Bez przyklejonego paska „Zadzwoń” na dole ekranu** (decyzja Mateo 2026-12-06).

## 11. Aktualność techniki
Przed układem i efektami sprawdź (Firecrawl, źródła z ostatnich 3 miesięcy: web.dev Baseline, notki wydań przeglądarek, Interop) nowe funkcje CSS i HTML, i użyj najnowszych z Baseline lub z fallbackiem. Skill `modern-css` ma tabelę poziomów A/B/C z datą. Zapis w `PROJEKT.md` → „Technika (data sprawdzenia)”. Nowa technika sprawdzona u klienta trafia do `biblioteka/efekty.md`.

## 12. Stopka i menu mobilne (decyzje Mateo 2026-12-07)
- Każdy projekt ma własną stopkę w `projekt/stopka.php` (funkcja `stopka_projektu($f, $logo)`, style w `kierunki/<nazwa>.css`). Układ czterech kolumn na ciemnym tle ze startera to tylko awaryjny zapas, nie wzór. Stopka różni się od poprzednich projektów tłem, układem (kolumny, rzędy, duży kontakt, pas z hasłem) i hierarchią. Dane kontaktowe w stopce z ikonami (telefon, mail, obszar działania, godziny; inline SVG, `aria-hidden`), rytm czytelny: kontakt wyraźnie większy od linków, linki pogrupowane z nazwą grupy.
- Menu mobilne: sam hamburger bez napisu „Menu”, po otwarciu zamienia się w X (`aria-expanded`, `aria-label` Otwórz/Zamknij menu). Bez osobnego wiersza „Zamknij menu”. Pozycje bez linii między nimi, wysokość 2,25 rem (submenu 2 rem; WCAG 2.2 wymaga min. 24 px), hover jako lekkie tło, aktywna strona kolorem marki i pogrubieniem z tłem. Panel na wysokość ekranu, przewijany.
- Zajęte wyglądy (nie powtarzać paletą, fontem display, kształtem ani układem hero i stopki): odprojektudorealizacji.pl (granat, limonka, pigułki i łuki, Bricolage + Onest); Studio Lak (kość słoniowa, wiśnia, Syne, usunięte ze startera); Studio Lumi (brzoskwinia, Unbounded, usunięte); FUGA v1 (cegła, bursztyn, Epilogue); FUGA (grafit, glina, szałwia, ostre krawędzie z jednym dużym rogiem, Hanken Grotesk + Instrument Sans, hero wachlarz próbników, stopka z kaflami i ogromnym znakiem firmy; tylko gałąź `demo-fuga-wykonczenia`, nie wzór). Świt (wzór salonu beauty, głęboka zieleń, mosiądz i perła, Playfair Display + Figtree, hero plakat z ogromnym znakiem „Świt” na zdjęciu, GSAP + Lenis tylko w wersji rozbudowanej; źródło danych na gałęzi `propozycja-wzor-swit`). Po każdym zaakceptowanym projekcie dopisz tu jego wygląd. Calówka (wzór stolarni, dąb i szałwia, Young Serif + Red Hat Text, hero: szuflada i fronty / szafa składana z formatek / strug odsłaniający kuchnię; źródło `projekt/wczep/`).
- Starter nie trzyma starych stron jako przykładów (decyzja Mateo 2026-12-07: Studio Lak usunięty, bo wracał jako „wzór”). `projekt/` w starterze to neutralne dane testowe silnika (Firma Przykładowa, kierunek `szkielet`); pamiątką po dawnych stronach są tylko `biblioteka/odciski/` do testu podobieństwa. Nie przywracaj starych kierunków, sekcji ani przykładów, żeby „coś sprawdzić”: silnik testuj na bieżącym `projekt/`.
- Przewijane listy poziome (np. oferta w `oferta-pasmo`): palec natywnie (overflow + scroll-snap), mysz przez przeciąganie i strzałki (`main.js`, tylko `hover: hover` i `pointer: fine`, z `data-drag` wyłączającym snap na czas przeciągania, klik po przeciągnięciu nie otwiera karty), klawiatura strzałkami. Lewa krawędź pierwszej karty = krawędź kontenera: `padding-inline: max(var(--gut), calc((100% - var(--max)) / 2))`, nie `100vw`.
- Kształt przycisków wynika z kierunku (`--btn-r`), nie z szablonu. W FUGA przycisk ma jeden duży zaokrąglony róg jak zdjęcia na podstronach (`--rog`), a `:focus-visible` nie nadpisuje promienia przycisku.
- Stopka: kontakt w 3 kaflach (ikona + etykieta nad wartością, żeby długi e-mail mieścił się w jednej linii), przyciski Zadzwoń i Napisz u góry, grupy linków, nota prawna i ogromny, ucięty znak firmy jako dekoracja (`::before` z `attr()`, `aria-hidden`; zwykły tekst dostaje od axe błąd kontrastu).

## 13. Co musi się różnić między projektami (2026-12-13)
Przed układem porównaj z wyglądami z sekcji 12 i zapisz w `PROJEKT.md` → „Kierunek wizualny” jedną linię na każdy punkt. Co najmniej 7 z 9 inne niż w poprzednim projekcie:
1. paleta (rodzina barw dominującej),
2. para fontów (display nigdy nie wraca),
3. język kształtu (ostre, jeden duży róg, łuki, pigułki, koła),
4. układ hero,
5. rytm teł (sekcja 3),
6. kontener i gęstość (`--max`, `--sekcja`),
7. skala nagłówków (`--h1`),
8. zestaw hoverów (sekcja 10),
9. stopka i podpis strony.

Pomocnicze rodziny stylistyczne (spokojna, edytorialna, przemysłowa) i trzy pokrętła (różnorodność układu, intensywność ruchu, gęstość treści) opisuje skill `mateo-static-www`, sekcja 5d. To menu do wyboru, nie szablony do kopiowania.
