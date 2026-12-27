# PLAN v2: strona główna „Włącznik” z HTML na WordPress + Elementor Pro, 1:1

Zastępuje wersję 1 (z wtyczką). **Bez wtyczki:** wszystko w Elementorze, kolory i typografia w Ustawieniach witryny.

Dla Sonneta, w nowym czacie. Najpierw przeczytaj `CLAUDE.md`, `PROJEKT.md`, ten plik i skill `wordpress-elementor`.
Wzór wyglądu: `src/index.html` (stan 799fc3e). Nie projektuj od nowa, nie zmieniaj tekstów i nie pytaj o rzeczy opisane tutaj.
Praca na gałęzi `propozycja-elementor`, tylko w katalogu `elementor/`. Wersji HTML nie ruszaj.
**Na działającej mateoreklama.pl niczego nie zmieniaj bez wyraźnego „ok” Mateo.** Do etapu 4 tylko próbny WordPress.

## 1. Zasada: co gdzie zapisujemy
Zawsze wybieraj najwyższy poziom, który wystarczy:

1. **Ustawienia witryny (globalne):** 15 kolorów i 9 stylów pisma „WŁ …”. Każdy widżet i kontener bierze je przez `__globals__`.
2. **Natywne ustawienia widżetu i kontenera:** układ, odstępy, siatka, tło, obramowanie, zaokrąglenia, cień, hover, wersja na telefon.
3. **Custom CSS na kontenerze sekcji** (`selector`): tylko to, czego Elementor nie ma: świecenie, zawieszone szyldy, przypięte realizacje, metki cen. Kolory zawsze jako `var(--e-global-color-wlzolty)`, nigdy kod koloru.
4. **Widżet HTML ze skryptem w sekcji:** tylko hero (przełączanie) i test „WordPress czy HTML”, plus jedna linijka w opiece.

Zmiana żółtego w Ustawieniach witryny ma zmienić całą nową stronę, łącznie z poświatami. To jeden z testów (punkt 8).
Nie używaj: własnej wtyczki, shortcode'ów, Custom CSS całej witryny (działałby na starych podstronach), elementów Atomic.

## 2. Pliki dla Mateo
| Plik | Gdzie |
|---|---|
| `fonty/*.woff2` (7 plików, gotowe) | Elementor > Editor > Custom Elements > fonty |
| `kit-wlacznik.zip` (kolory, style, fonty, nagłówek, stopka, strona) | Elementor > Narzędzia > Website Templates > Import |
| `strona-glowna.json`, `naglowek.json`, `stopka.json` | Szablony > Import |
| `zdjecia/` | Biblioteka mediów |

## 3. Kolory i fonty globalne (gotowe i sprawdzone)
**Zmiana 27.12.2026:** `globalne.php` zastąpił kit Elementora (`kit.py`): 15 kolorów i 23 style pisma w Ustawieniach witryny. Import tworzy nowy kit, dokłada „WŁ” do starych kolorów, a poprzedni kit zostaje. Układ sekcji (kolumny, odstępy, wyrównanie, szerokości, tablet i telefon) jest w polach panelu, przenosi go `panel.py`. `kit-wlacznik-pelny.zip` ustawia też style systemowe i zmieni stare podstrony, więc dopiero po ich przebudowie. Dalsze wzmianki o `globalne.php` są historyczne.

Kit 12 na żywej stronie obsługuje też stare podstrony. Jego 4 kolory systemowe i 4 style pisma **zostają bez zmian**. Nowe dopisujemy obok, jako własne kolory i style „WŁ”. Po przebudowie wszystkich podstron stare można usunąć.

- `globalne.php` dopisuje je ze stałymi ID (`wlzolty`, `wlnoc`, `wlh1`…), bo do nich odwołuje się JSON. Dodane ręcznie dostałyby losowe ID i szablon straciłby kolory. Przed zmianą zapisuje kopię ustawień w opcji `wl_globalne_kopia`.
- Odwołanie w JSON: `"__globals__": {"title_color": "globals/colors?id=wlbialy", "typography_typography": "globals/typography?id=wlh1"}`.
- Rozmiary płynne zostają: `{"unit":"custom","size":"clamp(2.7rem,5.2vw,6rem)"}`.
- Sekcja jasna i ciemna mają osobne kolory: `wlbialy`/`wlcichyc` na ciemnym, `wltusz`/`wlcichyj` na jasnym.
- „WŁ H2 średni” zastępuje cztery prawie równe rozmiary (firma, opieka, test, FAQ), różnica do 1,5 px na 1440. H2 usług, opinii i kontaktu oraz nagłówek firmy na telefonie mają rozmiar ustawiony w widżecie, bo różnią się wyraźnie.

**Fonty** (w Elementorze nazwij dokładnie tak; przedrostek WL, żeby Elementor nie wziął wersji z Google):
| Nazwa | Grubość | Plik | Gdzie |
|---|---|---|---|
| WL Archivo Expanded | 800 | `archivo-expanded-800` | wszystkie nagłówki |
| WL Archivo | 800 | `archivo-800` | przełączniki opieki, cena pakietu |
| WL Archivo | 700 | `archivo-700` | cytaty opinii |
| WL Familjen | 400, 500, 600, 700 | `familjen-grotesk-*` | cały tekst |

Razem ok. 100 KB zamiast 210 KB w wersji HTML. Polskie znaki są w każdym pliku. Napis na szyldzie „WIDAĆ Twoją firmę” zamień na krzywe w SVG, bo używa jeszcze innej szerokości pisma. Logo MATEOREKLAMA zamień na SVG w krzywych z `projekt/fonty/bebas-latin-wght.woff2` (`projekt/logo.svg` jest pusty), wtedy font Bebas nie jest potrzebny.

## 4. Sprawdzone w próbnym WordPressie (Elementor 4.4.4, bez Pro)
Pliki: `elementor/proba/`.
1. `globalne.php` dopisał 15 kolorów i 9 stylów, a drugie uruchomienie niczego nie zdublowało. Nagłówek, tekst i przycisk na starych stylach wyglądały identycznie przed i po.
2. H1 z globalnego stylu ma 74,88 px na 1440 i 43,2 px na 390, dokładnie jak w HTML.
3. Custom CSS z `var(--e-global-color-…)` działa. Bez Pro pole `custom_css` trzeba zasymulować: `proba/test_globalne.py` zamienia `selector` na klasę elementu i wstawia CSS do strony.
4. **Kit wchodzi w nowe elementy tam, gdzie nic nie ustawisz.** Przycisk dostał ze starego kitu odstępy 20/30 px i zaokrąglenie 50 px. Żywy kit daje też obrazkom zaokrąglenie 3 px i 20 px odstępu między widżetami. W każdym przycisku ustaw odstępy, zaokrąglenie i kolory hover, w obrazkach zaokrąglenie, w kontenerach `padding` i `flex_gap` (także zero).
5. CSS przepisany z HTML przegrywa, jeśli zostanie w `@layer`. Usuń warstwy i zacznij selektor od `selector`.
6. Przypięte realizacje działają na zwykłych kontenerach. Wewnętrzny kontener musi mieć `overflow:clip`, inaczej strona przewija się w bok. Żaden rodzic nie może mieć `overflow:hidden`.
7. FAQ: natywny Accordion (`nested-accordion`) daje `<details>`, pytania w `h3` i dane FAQPage (`faq_schema`).
8. Opieka: natywne Tabs (`nested-tabs`) z 4 kartami. Domyślnie otwiera się pierwsza, a ma być „Opiekun”, więc sekcja dostaje krótki skrypt klikający trzecią kartę.
9. Kontener może być linkiem (`html_tag: "a"`), wtedy bez drugiego linku w środku.

**Niesprawdzone, bo wymagają Pro:** mega menu, prawdziwe pole Custom CSS, wgranie fontów. Na początku etapu 1 poproś Mateo o ZIP Elementor Pro (nie dodawaj go do repo). Bez ZIP-a nagłówek sprawdzisz dopiero na szkicu w etapie 4.

## 5. Mapa sekcji
Sekcja = kontener `section` na pełną szerokość, tło z globalnych. Jak najmniej kontenerów w kontenerach.

| # | Sekcja | Natywnie | Custom CSS / HTML |
|---|---|---|---|
| N | Nagłówek | logo (image), Menu z Pro (mega menu): 5 pozycji, w „Oferta” kontener z 6 usługami (icon-box) | menu na telefonie na pełny ekran |
| 1 | Hero, ID `hero` | H1, lead, przycisk; szyld jako 3 obrazki; 3 pary zrzutów (image) z linkami | nakładanie warstw, migotanie, ramka przeglądarki i telefonu; HTML: SVG z napisem, przełącznik, skrypt |
| 2 | Usługi | H2; 6 kontenerów-linków: nazwa, opis, ikona strzałki; osobny link „Prosta strona HTML” | żółte pole przy przewijaniu |
| 3 | Realizacje | H2, tekst; 8 kontenerów-linków: obrazek, nazwa, rodzaj; przycisk | przypięcie, przesuw, pasek postępu |
| 4 | Opinie | H2, tekst, link; 3 kontenery: gwiazdki (rating), cytat, autor | linki szyldów, kołysanie |
| 5 | Firma i ceny | H2, H3, teksty; cennik: tabela w text-editor | metka ceny |
| 6 | Kroki | H2; 4 kontenery: ikona SVG, H3, opis | rosnąca linia |
| 7 | Opieka | H2, tekst, link; Tabs z 4 pakietami | przełącznik przy nazwie; HTML: 1 linijka |
| 8 | Test | H2 | HTML: całość z `pd-wybor` |
| 9 | FAQ | H2, linki, Accordion z 6 pytaniami | kropka przy pytaniu |
| 10 | Kontakt, ID `kontakt` | H2, tekst, przycisk, linki | brak |
| S | Stopka | telefon (heading z linkiem), icon-list, linki, prawa autorskie | zapalanie numeru |

- Treści bierz skryptem z `projekt/strona.json`; pakiety z `strony.pakiety`, sekcja `pd-pakiety`. `alt` bez zmian.
- `elementor/buduj.py` składa 3 pliki JSON. Poprawki rób w nim, nie w JSON-ie.
- Ikony: SVG wyjęte z `src/index.html` (te same Phosphor co w HTML), wstawione jako ikona SVG w widżecie. Gdy import ich nie przyjmie, daj je w widżecie HTML i zapisz to w `STAN.md`.
- **Progi ekranu:** HTML zmienia układ przy 960 px, Elementor przy 1024 i 767 px. Używaj progów Elementora i nie dodawaj nowych (żywa strona ma już własny próg 1600). Między 961 a 1024 px będzie więc układ tabletowy.
- **Edytor:** przypięcie, ruch i ukrywanie zaczynaj od `body:not(.elementor-editor-active) selector`, żeby Mateo mógł kliknąć każdy element.
- Ruch tylko w `@media (prefers-reduced-motion: no-preference)`. Bez JS widać szyld i całą treść.
- `/strony-html/` nie istnieje w WordPressie (404). Linki prowadzą na razie do `https://odprojektudorealizacji.pl/`.

## 6. Stan żywej strony (27.12.2026)
- Elementor 4.4.4, Hello Elementor + child theme, kit 12. Strona główna 3583, nagłówek 769, stopka 38.
- Title i description w Yoast zostają takie same.
- Jest już Organization z Yoast i osobny LocalBusiness. Nie dodawaj drugiego.
- Cache: WP Super Cache i LiteSpeed Cache. Fragment WPCode 4902 wczytuje z góry stare fonty i stare zdjęcie hero.

## 7. Etapy
**Etap 1, pilot (Sonnet).** Globalne, nagłówek, stopka, hero w próbnym WordPressie. W teście odtwórz stary kit 12 (jest w `proba/test_globalne.py`), inaczej nie zobaczysz jego wpływu. Porównanie z punktu 8, zrzuty 1440 i 390 obok siebie do Mateo. **Stop.**

**Etap 2, ocena (Opus, krótki czat).** Tylko lista różnic i błędów. Poprawia Sonnet.

**Etap 3, pozostałe 9 sekcji (Sonnet).** Kolejność: usługi, firma, kroki, opinie, kontakt, FAQ, opieka, test, realizacje. Po każdej pomiar i commit. Na końcu 3 pliki JSON i zrzuty całości. **Stop.**

**Etap 4, szkic na mateoreklama.pl (po „ok”).**
**Obowiązuje `wdrozenie/WDROZENIE.md` (28.12.2026).** Instalator zamiast importu kitu. Kroki poniżej są historyczne.
1. Kopia zapasowa.
2. Wgraj `zdjecia/` do `wp-content/uploads/wl/` i `fonty/` do `wp-content/uploads/wl-fonty/`, włącz w Elementorze niefiltrowane pliki (SVG). Zaimportuj `kit-wlacznik.zip`. W Elementor > Custom Fonts otwórz każdy z 3 fontów „WL” i kliknij Aktualizuj (importer Pro ich nie włącza). Wpisz alty zdjęć w Bibliotece mediów. Sprawdź 3 stare podstrony: bez zmian.
3. Podmień w JSON adresy zdjęć na adresy z Biblioteki mediów.
4. Szkic strony „Strona główna Włącznik”, noindex, wstaw szablon, Yoast skopiuj z 3583.
5. Nagłówek i stopka z warunkiem wyświetlania **tylko na tej stronie**. Szablony 769 i 38 bez zmian.
6. Sprawdź edycję: zmiana tekstu, zdjęcia i globalnego koloru. Mateo ogląda szkic po zalogowaniu. **Stop.**

**Etap 5, podmiana (po „publikuj”).**
1. Opublikuj, zdejmij noindex, ustaw w Ustawienia > Czytanie.
2. WPCode 4902: na nowej stronie wyłącz stare fonty i stare hero.
3. LiteSpeed: sprawdź, czy łączenie i opóźnianie CSS i JS nie psuje hero. Wyczyść oba cache.
4. Jako niezalogowany: canonical, brak noindex, jeden H1, jedno FAQPage, jeden LocalBusiness, brak linków 404.
5. PageSpeed 3 razy: na telefonie co najmniej 90 (stara miała 95), LCP do 2,5 s, CLS do 0,1.

**Powrót:** opublikuj 3583, ustaw ją w Ustawienia > Czytanie, przywróć 4902, wyczyść cache. Globalne „WŁ” mogą zostać, niczego starego nie zmieniają.

## 8. Kiedy sekcja jest „1:1”
`elementor/porownaj.py` porównuje `src/index.html` z próbnym WordPressem:
- wysokość sekcji: różnica do 8 px,
- krój, grubość, rozmiar i kolor H1, H2, tekstu i przycisków (H2 średni: do 1,5 px),
- tekst sekcji: identyczny,
- brak przewijania w bok: 1440, 1366, 1024, 768, 390, 320,
- zmiana `wlzolty` na inny kolor zmienia wszystkie żółte miejsca, a wyszukanie `#FFC937` w plikach JSON daje 0 trafień.

| Sekcja | 1440 × 900 | 768 × 900 | 390 × 844 |
|---|---|---|---|
| nagłówek | 86 | 86 | 86 |
| hero | 900 | 900 | 844 |
| usługi | 753 | 876 | 877 |
| realizacje | 2160 | 904 | 876 |
| opinie | 498 | 987 | 1127 |
| firma i ceny | 790 | 1185 | 1537 |
| kroki | 616 | 797 | 984 |
| opieka | 815 | 959 | 1066 |
| test | 633 | 518 | 649 |
| FAQ | 709 | 949 | 1165 |
| kontakt | 367 | 426 | 553 |
| stopka | 776 | 992 | 1037 |

Do tego: `validate_template.py --allow-pro` 0 błędów, axe 0, menu z klawiatury i na WebKit, 0 błędów konsoli.

## 9. Kiedy przejść na Opus
Tylko gdy ten sam błąd wraca po dwóch próbach. Opisz go w `elementor/STAN.md`.

## 10. Do potwierdzenia przez Mateo przed etapem 5
- liczba „28 opinii w Google” i zgoda na cytowanie trzech opinii,
- podmiana samej strony głównej albo czekanie na główne podstrony (zalecane, bo stare podstrony mają stary nagłówek i stopkę).

## 11. Po każdym etapie
`elementor/STAN.md` (do 150 słów), commit na `propozycja-elementor`, pliki do czatu.
