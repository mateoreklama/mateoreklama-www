# PLAN: strona główna „Włącznik” z HTML na WordPress + Elementor Pro, 1:1

Dla Sonneta, w nowym czacie. Najpierw przeczytaj `CLAUDE.md`, `PROJEKT.md`, ten plik i skill `wordpress-elementor`.
Wzór wyglądu: `src/index.html` z tej gałęzi (stan 799fc3e). Nie projektuj od nowa, nie zmieniaj tekstów i nie pytaj o rzeczy opisane tutaj.
Praca na gałęzi `propozycja-elementor`, wyłącznie w katalogu `elementor/`. Wersji HTML nie ruszaj.

**Na działającej mateoreklama.pl niczego nie zmieniaj bez wyraźnego „ok” Mateo.** Do etapu 4 pracujesz tylko w próbnym WordPressie.

## 1. Założenia
- mateoreklama.pl zostaje na WordPressie. „Włącznik” zastępuje wstrzymany projekt na kicie Craftive.
- Zakres: nagłówek, stopka, strona główna. Podstrony zostają stare do osobnego etapu.
- Elementor v3: kontenery i zwykłe widżety, bez elementów Atomic (`e-*`).
- Teksty, zdjęcia, ceny i linki Mateo zmienia w Elementorze. Wygląd i ruch siedzą we wtyczce.

## 2. Co trafia do Mateo
| Plik | Do czego | Gdzie wgrać |
|---|---|---|
| `mateo-wlacznik.zip` | mała wtyczka: CSS, JS, fonty, zdjęcia, ikony, shortcode nagłówka i sceny hero | Wtyczki > Dodaj > Wyślij na serwer |
| `strona-glowna.json` | szablon strony | Szablony > Import |
| `naglowek.json` | szablon nagłówka | Szablony > Import |
| `stopka.json` | szablon stopki | Szablony > Import |

Dlaczego wtyczka, a nie Custom CSS w Elementorze: CSS ma ok. 105 KB razem z podstronami, potrzebne są fonty i skrypty, a wtyczkę da się wgrać z telefonu, sprawdzić bez Elementor Pro i wyłączyć jednym kliknięciem.

## 3. Stan żywej strony (sprawdzone 27.12.2026)
- Elementor 4.4.4, motyw Hello Elementor + `hello-theme-child-master`, zestaw ustawień (kit) ID 12.
- Obecna strona główna: ID 3583. Nagłówek: szablon 769. Stopka: szablon 38.
- Kit 12 obsługuje wszystkie podstrony. **Nie zmieniaj kolorów, fontów ani szerokości globalnych** i nie importuj `globals.json`, bo zepsujesz stare podstrony.
- Title i description w Yoast są już dobre i mają zostać takie same.
- Yoast daje Organization, WebSite i WebPage, a osobny skrypt LocalBusiness. Nie dodawaj drugiego LocalBusiness. Ustal w etapie 4, skąd jest ten skrypt i czy zostanie na nowej stronie.
- Cache: WP Super Cache (strony) i LiteSpeed Cache (obiekty, CSS i JS). Fragment WPCode 4902 wczytuje z góry stare fonty i stare zdjęcie hero.
- Wszystkie adresy z menu i treści działają, **oprócz `/strony-html/` (404)**. Na `/montaz-reklam-i-oklejanie/` nie ma kotwicy `#oklejanie` (link i tak otworzy stronę).

## 4. Sprawdzone w próbnym WordPressie (Elementor 4.4.4 bez Pro)
Pliki próby: `elementor/proba/`. Wnioski są wiążące:
1. **CSS w `@layer` przegrywa z Elementorem.** Przy przenoszeniu usuń wszystkie `@layer` (rozwiń ich zawartość, zachowaj kolejność warstw) i poprzedź selektory klasą `.wl`. Reguła `.wl .bezw h2.elementor-heading-title` wygrywa, ta sama w warstwie nie.
2. **Każdy kontener ma domyślnie 10 px marginesu wewnętrznego i 20 px odstępu.** Wyzeruj je raz: `.wl .e-con{--padding-top:0px;--padding-right:0px;--padding-bottom:0px;--padding-left:0px;--row-gap:0px;--column-gap:0px}`, potem ustaw właściwe wartości w sekcjach. Sprawdź w wyniku, że `padding` i `gap` mają naprawdę 0.
3. **Przypięta scena działa.** `position:sticky` i `animation-timeline` ruszają się poprawnie na zwykłych kontenerach (sekcja 2160 px przy ekranie 900 px, jak w oryginale). `.re-st` musi mieć `overflow:clip`; bez tego strona przewija się w bok o 215 px. Żaden przodek sceny nie może mieć `overflow:hidden`.
4. **Kontener może być linkiem** (`html_tag: "a"` + `link`), z widżetami w środku. Nie wkładaj wtedy do niego drugiego linku.
5. **FAQ na widżecie `nested-accordion`** daje prawdziwe `<details>`, pytania w `h3`, jedno otwarte naraz i dane FAQPage z ustawienia `faq_schema`. Każda odpowiedź to osobny kontener w `elements`.
6. Kontener nie może być `ul`/`li`. Listy rób jako `div`; prawdziwą listę daj w widżecie `text-editor`.
7. Import działa mechanizmem Elementora. Nieznane jest zachowanie z Pro: sprawdzisz je dopiero w etapie 4 albo z ZIP-em Elementor Pro od Mateo.

## 5. Wtyczka `mateo-wlacznik`
```
elementor/mateo-wlacznik/
  mateo-wlacznik.php     ładowanie plików, klasa body, shortcode'y
  css/wlacznik.css       tokeny + baza + sekcje strony głównej, nagłówek, stopka
  css/edytor.css         poprawki tylko do edytora Elementora
  js/wlacznik.js         menu, hero, fokus w realizacjach, opieka, test
  fonty/  img/  ikony/
```
- **Tylko na nowej stronie:** ładuj pliki i dodawaj klasę `wl` do `body`, gdy `is_page('strona-glowna-wlacznik')` (działa też po ustawieniu jej jako głównej). Do edycji szablonów nagłówka i stopki dodaj ładowanie na `elementor/preview/enqueue_styles`. Stare podstrony nie mogą dostać ani jednego bajtu z wtyczki.
- **CSS:** z `baza/baza.css`, `baza/ruch.css`, `kierunki/wlacznik.css` (bez barw `.kl-*`) i 10 plików sekcji. Weź tylko użyte reguły, cel to maks. 45 KB. Reset ogranicz do `.wl`. Tokeny z `:root` przenieś na `.wl`, a tokeny `.jasna` na `.wl .jasna`.
- **Style Elementora:** nagłówki i przyciski dostają fonty i kolory z kitu 12. Nadpisz `.elementor-heading-title`, `.elementor-button` i `.elementor-widget-text-editor` w obrębie `.wl`. Bez `!important`, o ile się da.
- **Fonty:** 5 plików z `projekt/fonty/`, `font-display:swap`. Z góry wczytaj tylko Archivo latin i Familjen latin. Nie dodawaj ich w Elementorze, żeby nie pobrał wersji Google.
- **JS:** z `statyczne/main.js` weź menu, hero i fokus w realizacjach; do tego `wl-opieka.js` i `pd-wybor.js`. Resztę (formularze, wzory, stare sekcje) pomiń. `defer`, bez jQuery. Klasę `js` na `<html>` ustaw krótkim skryptem w `wp_head`.
- **Edytor:** `css/edytor.css` pokazuje wszystkie karty opieki, wyłącza przypięcie i animacje i ustawia realizacje w zwykły rząd. Inaczej Mateo nie kliknie w ukryte elementy.
- **PHP:** `ABSPATH`, wszystko przez `esc_*`, wersja plików z `filemtime`. Na koniec skill `wp-guard`.

### Shortcode'y (widżet Shortcode)
- `[wl_naglowek]`: znaczniki z `projekt/naglowek.php`. Pozycje bierze z menu WordPressa: lokalizacja `wl-glowne` (5 pozycji) i `wl-oferta` (6 usług: nazwa, opis z pola „Opis”, ikona z klasy pozycji, np. `ik-printer`). Gdy menu nie istnieje, użyj listy ze `strona.json`. Dlaczego nie Nav Menu z Pro: nie odtworzy panelu 6 usług z ikonami i pełnoekranowego menu na telefonie.
- `[wl_hero_scena]`: warstwy szyldu, SVG z napisem, okno przeglądarki i telefon z trzema stronami. Lista stron w jednej tablicy na początku pliku.
- `[wl_hero_przelacznik]`: „Na ulicy / W internecie” i pauza.

## 6. Mapa sekcji
Każda sekcja to kontener `section`, pełna szerokość, klasa z tabeli. Wewnątrz jak najmniej kontenerów. `aria-labelledby` pomiń, skoro bez Pro nie da się go dodać.

| # | Sekcja, klasy | Natywne widżety (Mateo edytuje) | Z wtyczki |
|---|---|---|---|
| 1 | Hero `hero`, ID `hero` | H1, lead, przycisk „Wyceń projekt” → `#kontakt` | scena, przełącznik |
| 2 | Usługi `jasna sek ul` | H2; 6 kontenerów-linków: nazwa (heading `span`), opis; osobno link „Prosta strona HTML” | strzałka w CSS |
| 3 | Realizacje `re` > `re-st` > `re-rzad` | H2, tekst; 8 kontenerów-linków: image, nazwa, rodzaj; przycisk „Wszystkie realizacje” | pasek postępu w CSS |
| 4 | Opinie `op` | H2, tekst, link; 3 kontenery: treść opinii, autor | gwiazdki i zawieszenie w CSS |
| 5 | Firma i ceny `jasna sek fi` | H2, H3, teksty, linki; cennik jako tabela HTML w text-editor | metki cen (`span.metka`) |
| 6 | Kroki `sek kr-s` | H2; 4 kontenery: H3, opis, link | ikony w kółkach, linia |
| 7 | Opieka `jasna sek wo` | H2, tekst, link; 4 karty pakietów: H3, cena, opis, lista | przełączniki buduje JS z H3 kart |
| 8 | Test `sek wy` | H2; porównanie w dwóch kolumnach (widać bez JS) | quiz w widżecie HTML |
| 9 | FAQ `jasna sek fq` | H2, linki; `nested-accordion` z 6 pytaniami ze `strona.json` | kropka i plus w CSS |
| 10 | Kontakt `sek ko`, ID `kontakt` | H2, tekst, przycisk, linki, e-mail | brak |
| S | Stopka `stopka` | wielki telefon (heading z linkiem), adres, 2 listy linków, prawa autorskie | zapalanie numeru w CSS |

- **Treści** bierz skryptem z `projekt/strona.json`, nie przepisuj ręcznie. Pakiety opieki są w `strony.pakiety`, sekcja `pd-pakiety`.
- **Generator:** `elementor/buduj.py` składa 3 pliki JSON. Poprawki rób w generatorze, nie w JSON-ie. Wzór funkcji: zawartość `proba/spike.json`.
- **Stan hero:** atrybut `data-s` ustawia JS. W CSS stanem domyślnym jest szyld, także bez atrybutu.
- **Realizacje i hero:** `alt` dokładnie jak w `strona.json`. Zdjęcia rzędu `loading="lazy"`, `k-noc` z `fetchpriority="high"`.
- **`/strony-html/`** nie istnieje w WordPressie, więc 4 miejsca (menu, usługi, test, stopka) prowadzą na razie do `https://odprojektudorealizacji.pl/`. Trzymaj ten adres w jednej stałej.
- **Zdjęcia realizacji:** w JSON adresy `https://mateoreklama.pl/wp-content/plugins/mateo-wlacznik/img/...`. Gdy wtyczka jest już wgrana, Elementor powinien przy imporcie skopiować je do Biblioteki mediów. Potwierdź to w próbie z adresem lokalnym. Jeśli nie skopiuje, zdjęcia i tak zadziałają z wtyczki.

## 7. Etapy
### Etap 1. Pilot: wtyczka, nagłówek, stopka, hero (jeden czat, Sonnet)
1. Skopiuj `test_playground.py` ze skilla do `elementor/test.py` i dodaj: instalację wtyczki z ZIP-a (tak jak `--pro`), stronę o slugu `strona-glowna-wlacznik`, prawdziwe menu, zrzuty hero, nagłówka i stopki razem.
2. Zbuduj wtyczkę, nagłówek, stopkę i hero.
3. Porównaj z oryginałem (punkt 8), popraw, wyślij Mateo zrzuty obok siebie: 1440 i 390.
4. **Stop.** Czekaj na „ok”.

### Etap 2. Ocena pilota (krótki czat na Opusie)
Opus dostaje zrzuty oryginału i WordPressa oraz `mateo-wlacznik.php`. Ma wypisać różnice i błędy, bez przebudowy. Poprawki robi Sonnet.

### Etap 3. Pozostałe 9 sekcji (Sonnet)
Kolejność: usługi, firma, kroki, opinie, kontakt (proste), potem FAQ, opieka, test, na końcu realizacje. Po każdej sekcji pomiar i commit. Na końcu paczka 4 plików i zrzuty całej strony. **Stop.**

### Etap 4. Szkic na mateoreklama.pl (po „ok” Mateo)
1. Kopia zapasowa (All-in-One WP Migration).
2. Wgraj i włącz wtyczkę. Sprawdź 3 stare podstrony: nic się nie zmieniło.
3. Utwórz menu, potem **szkic** strony „Strona główna Włącznik”, slug `strona-glowna-wlacznik`, układ „Elementor pełna szerokość”, wstaw szablon. Yoast: title i description skopiowane z 3583, noindex.
4. Zaimportuj nagłówek i stopkę. Warunek wyświetlania: **tylko ta strona**. Szablony 769 i 38 zostają bez zmian.
5. Sprawdź podgląd szkicu na telefonie i komputerze oraz to, czy strona otwiera się i zapisuje w edytorze. Tu pierwszy raz działa prawdziwy Elementor Pro.
6. Mateo ogląda szkic (musi być zalogowany). **Stop.**

### Etap 5. Podmiana strony głównej (dopiero po „publikuj”)
1. Opublikuj stronę, zdejmij noindex.
2. Ustawienia > Czytanie > strona główna: nowa. Stara 3583 zostaje jako szkic.
3. WPCode 4902: na nowej stronie wyłącz wczytywanie starych fontów i starego hero.
4. LiteSpeed: wyklucz `mateo-wlacznik` z łączenia, opóźniania i usuwania nieużywanego CSS i JS. Wyczyść oba cache.
5. Sprawdź jako niezalogowany: canonical `https://mateoreklama.pl/`, brak noindex, jeden H1, jedno FAQPage, jeden LocalBusiness, linki bez 404.
6. PageSpeed 3 razy. Stara strona miała 95 na telefonie, cel nowej: co najmniej 90, LCP poniżej 2,5 s, CLS poniżej 0,1.

**Powrót do starej wersji:** Ustawienia > Czytanie > strona 3583 (najpierw ją opublikuj), wyłącz wtyczkę, włącz z powrotem WPCode 4902, wyczyść cache.

## 8. Kiedy sekcja jest „1:1”
Skrypt `elementor/porownaj.py` otwiera `src/index.html` i próbny WordPress w tych samych szerokościach i porównuje:
- wysokość sekcji (tabela niżej), dopuszczalna różnica 8 px,
- rozmiar, grubość, krój i kolor H1, H2, tekstu i przycisków: bez różnic,
- tekst sekcji po usunięciu białych znaków: identyczny,
- brak przewijania w bok: 1440, 1366, 1024, 768, 390, 320,
- zrzuty obok siebie w stanie zapalonym i „W internecie”.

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

Do tego: `validate_template.py` 0 błędów, axe 0, menu z klawiatury i na WebKit, działanie bez JS i przy ograniczonym ruchu, 0 błędów konsoli.

## 9. Kiedy przejść na Opus
Zostań na Sonnecie. Zmień model tylko, gdy ten sam błąd wraca po dwóch próbach (najpewniej hero na telefonie albo przypięte realizacje). Opisz wtedy błąd i pliki w `elementor/STAN.md`.

## 10. Do potwierdzenia przez Mateo przed etapem 5
- liczba „28 opinii w Google” jest aktualna i można cytować trzy opinie,
- stare podstrony przez jakiś czas będą miały stary nagłówek i stopkę, albo podmiana czeka na przebudowę głównych podstron.

## 11. Po każdym etapie
Zaktualizuj `elementor/STAN.md` (do 150 słów: co zrobione, następny krok, decyzje, pliki), commit na `propozycja-elementor`, wyślij Mateo pliki do czatu.
