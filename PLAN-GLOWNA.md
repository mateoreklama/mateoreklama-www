# PLAN: poprawki strony głównej (26.12.2026)

Dla Sonneta w nowym czacie. Najpierw przeczytaj `CLAUDE.md`, `PROJEKT.md`, `WYGLAD.md`, potem ten plik i obejrzyj `plansze/hero-laptop.jpg`.
Kierunek „Włącznik” zostaje. Nie projektuj od nowa i nie pytaj o rzeczy, które tu są. Zmiany w `projekt/`, `kierunki/`, `statyczne/`, `silnik/`, nigdy ręcznie w `src/`.
Praca na `main`, podgląd na Vercel. **Nic na VPS.** Nie uruchamiaj żadnego workflow. Tokenu podglądu nie zapisuj w repo ani w dzienniku.

## Decyzje Mateo (26.12)
- Hero zmienia się samo: szyld „WIDAĆ Twoją firmę”, potem w jego miejscu laptop i telefon ze stroną klienta.
- Sekcja „Strona też ma włącznik” znika. Przycisk „Zgaś szyld” też.
- Test „WordPress czy HTML” przechodzi niżej, za opiekę.
- Realizacje pół na pół: 4 szyldy i witryny, 4 strony www.
- Nagłówek zawsze czarny (zrobione, nie ruszać).

## Co wykazał przegląd (1440 × 900 i 390 × 844)
1. Strona ma ok. 12 600 px na komputerze i 15 200 px na telefonie. Prawie połowa na komputerze to dwie przypięte sceny: „Strona też ma włącznik” (2700 px) i realizacje (3060 px).
2. „Zgaś szyld” niczego nie sprzedaje, a stronę www widać dopiero po zgaszeniu szyldu.
3. Realizacje zaczynają się po ponad 5 ekranach, a wśród 9 prac jest jeden szyld, choć hero mówi o szyldach.
4. „Wyceń projekt” prowadzi na dół, a tam drugi „Wyceń projekt” otwiera program pocztowy (`mailto:`). Formularz z `/kontakt/` nie ma linku w treści strony głównej.
5. W „Co włączamy” usługi są szare, a opisy na komputerze znikają poza środkiem ekranu. Nie widać, że to linki.
6. Na telefonie nazwy w cenniku łamią się na 3 wiersze przez szerokie metki z ceną.
7. FAQ na komputerze ma pustą lewą kolumnę.
8. Nagłówek „Agencja reklamowa w Łodzi…” ma na telefonie 6 wierszy.

## Nowa kolejność sekcji (`strony.index.sekcje`)
hero → usługi → realizacje → opinie → firma i ceny → kroki → opieka → test HTML/WordPress → FAQ → kontakt.
Ustaw `jasna` tak, żeby ciemne i jasne tła szły na przemian (24.12: „pół na pół”). Żółte opinie liczą się jako osobny ton. Dwie sekcje w tym samym kolorze nie mogą stać obok siebie.

## Etap 1. Hero
Pliki: `projekt/sekcje/wl-hero.php`, `wl-hero.css`, blok „Włącznik w hero” w `statyczne/main.js`. Sprawdzony szkic CSS laptopa i telefonu: `plansze/hero-sprzet.css` (przenieś, kolory zamień na tokeny w `@layer tokens` kierunku). H1 i lead bez zmian.

**Kadry:** szyld → Pole pod Namiotem → szyld → WoodWik → szyld → Rajskie Manu → od początku. Szyld świeci 4 s, strona 5 s.
- Zdjęcia: `r-polepodnamiotem-pl-d` i `-m1`, `r-woodwik-pl-d` i `-m1`, `r-rajskie-com-pl-d` i `-m1` (już są w repo). Każda strona jako para w `.sp`, jedna widoczna.
- Szyld gaśnie jak teraz (`zapal`), zdjęcie ściany ciemnieje i rozmywa się, sprzęt wchodzi przezroczystością i `translate` do 1rem w ok. 0,6 s. Potem ekran zapala się krótkim mignięciem.
- Rozmycia nie animuj filtrem. Połóż drugą, wcześniej rozmytą i ciemną wersję zdjęcia (`k-noc-tlo`, 480 px wystarczy) i zmieniaj jej `opacity`.
- Usuń warstwy `ww`, `k-swiatlo-www`, `pole-kadr`, a po usunięciu sekcji także `pole-duze`. Najpierw `grep`, czy nic innego ich nie używa. Usuń też ich pliki webp z `src/`.

**Przełącznik** zamiast przycisku `#wl`: dwa przyciski w `role="group"` z etykietą „Co pokazać”: „Na ulicy” i „W internecie”, stan w `aria-pressed`. Aktywny jest jasny, bo żółty ma zostać tylko dla „Wyceń projekt”. Obok mały przycisk pauzy (ikona Phosphor, min. 24 px, `aria-label` „Zatrzymaj zmianę” lub „Wznów zmianę”), bo ruch dłuższy niż 5 s musi dać się zatrzymać (WCAG 2.2.2).
- Kliknięcie wyboru zatrzymuje automat. Automat stoi też, gdy hero jest poza ekranem (`IntersectionObserver`), karta jest ukryta albo w hero jest fokus z klawiatury.
- `prefers-reduced-motion`: bez automatu, przełącznik działa bez animacji. Bez JS: sam szyld, bez przełącznika.
- Pod laptopem podpis z linkiem do realizacji, np. „WoodWik, sklep internetowy”. Tylko widoczny kadr jest dostępny dla czytnika i klawiatury (`inert` na pozostałych). Bez `aria-live`.

**Wydajność:** LCP zostaje na szyldzie lub H1. Zdjęcia sprzętu nie mogą startować z HTML: pierwszą parę wczytaj po `load`, kolejne tuż przed pokazaniem. Na telefonie `sizes` ok. 75vw dla laptopa i 20vw dla telefonu. CLS 0.

**Telefon:** sprzęt wyśrodkowany pod nagłówkiem. Przy 360 × 640 H1 nachodzi na szyld i laptop (widać na szkicu), więc dla ekranów do 60rem szerokości i 44rem wysokości zmniejsz scenę albo daj hero większą `min-height`. Sprawdź 390 × 844, 360 × 640, 320 × 568 i 1280 × 680: tekst nie zasłania sprzętu, przyciski mieszczą się w hero.

## Etap 2. Usunięcie „Strona też ma włącznik”
Usuń wpis `wl-strona` z `strona.json` oraz `wl-strona.php` i `wl-strona.css` (używa ich tylko strona główna). Informacja „Gotowa od 14 dni” jest już w usługach, więc nic nie ginie. Popraw wzmiankę o tej scenie w `PROJEKT.md` (odstępstwa).

## Etap 3. Co włączamy
- Nazwy i opisy czytelne od razu, bez znikania. Nazwa w `--tekst-1`, opis w `--cichy`, w każdym stanie min. 4,5:1.
- Efekt świecenia zostaje: wiersz w środku ekranu jest żółty z poświatą, reszta jasna zamiast szarej.
- Po prawej strzałka w kółku, żeby było widać, że to link. Na myszce i fokusie wiersz świeci, a strzałka przesuwa się o 4 px.
- „Szyldy” i „Oklejanie” prowadzą na tę samą stronę. Dodaj kotwicę do części o foliach na `/montaz-reklam-i-oklejanie/` i skieruj tam „Oklejanie” (`#oklejanie`). Uwzględnij `scroll-margin-top`.
- Dodaj do „Strony www” drugą, małą linię z linkiem „Prosta strona HTML” do `/strony-html/`. Link nie może być zagnieżdżony w linku.
- Całość w jednym ekranie 1440 × 900.

## Etap 4. Realizacje, pół na pół
Lista w `wl-realizacje`, na przemian:
1. Taniej Auto, witryna i szyld (`taniej-auto-bok`) → jego realizacja
2. Rajskie Manu, strona (`rajskie-manu-desk`) → jego realizacja
3. Food Art, podświetlane logo (`g-food-art`) → `/realizacje/`
4. WoodWik, sklep (`woodwik-desk`) → jego realizacja
5. dr Irena Kopeć, kaseton LED (`g-kopec-kaseton`) → `/realizacja/strona-internetowa-drirenakopec-pl/`
6. Vorster, strona (`vorster-desk`) → jego realizacja
7. Łódka Optyk Kids, witryna (`g-lodka-kids`) → `/realizacje/`
8. Greg Garden, strona (`greg-garden-desk`) → jego realizacja

- Tekst obok nagłówka po zmianie jest nieprawdziwy („każdy ma osobną stronę”). Nowy: „Szyldy, witryny i strony, które zrobiliśmy dla firm z Łodzi i okolic.” Przed użyciem sprawdź w realizacjach, czy wszystkie 8 firm jest z regionu; gdy choć jedna nie jest, użyj „Szyldy, witryny i strony naszych klientów.”
- Klasę `foto` nadawaj z danych (nowe pole), a nie po nazwie pliku w PHP.
- Pod nazwą mała druga linia z rodzajem pracy: „szyld”, „witryna”, „strona www”.
- „Wszystkie realizacje” jako wyraźny przycisk, na telefonie pod rzędem.
- Wysokość sceny z 340vh do ok. 240vh. Na telefonie bez przypinania: zwykłe przesuwanie palcem ze `scroll-snap`, widoczny kawałek następnej karty. Popraw w `main.js` obsługę fokusu dla tego przypadku.

## Etap 5. Droga do wyceny
- „Wyceń projekt” w hero prowadzi do `#kontakt`, jak teraz.
- W sekcji kontaktu główny przycisk „Wyceń projekt” prowadzi do formularza `/kontakt/`, nie do `mailto:`. Zmień to w danych (`przycisk`) dla wszystkich stron, które używają `wl-kontakt` bez własnego przycisku. Adres e-mail zostaje jako zwykły link.
- Formularz działa dopiero na serwerze. Na Vercel pokazuje adres e-mail i tak ma zostać.
- Telefon w stopce bez zmian, bez przyklejonego paska.

## Etap 6. Drobne poprawki
- **Cennik na telefonie:** mniejsza metka (ok. 0,95rem, mniejsze odstępy), nazwa najwyżej w 2 wierszach przy 390 px. Kwoty i „od” bez zmian.
- **Nagłówek firmy:** na telefonie mniejszy stopień pisma, najwyżej 4 wiersze. Treść bez zmian.
- **FAQ:** w lewej kolumnie pod nagłówkiem krótkie „Nie ma tu Twojego pytania?” z linkami do `/faq/` i telefonu. 6 pytań zostaje.
- **Kroki:** pierwszy krok z linkiem do briefu.
- **Opieka:** nad przełącznikami jedno zdanie, po co jest opieka: „Aktualizujemy WordPressa i wtyczki, a w wyższych pakietach wprowadzamy też zmiany na stronie.” Na telefonie wybrany pakiet widoczny od razu pod przełącznikami.
- **Opinie:** „28 opinii” to liczba wpisana na stałe. Zapisz w `PROJEKT.md` („Przed publikacją”), żeby Mateo ją sprawdził.
- Nowe teksty przepuść przez zasady `humanizer`. Bez nowych liczb i obietnic.

## Kontrole (lokalnie, bez GitHub Actions)
1. `python3 silnik/obrazy.py`, `python3 silnik/og.py` (zmienia się hero), `php silnik/build.php`.
2. `check_site.py src` 0 błędów, `html-validate` 0, axe 0 na wszystkich stronach, w hero osobno w obu stanach i po pauzie.
3. Brak poziomego przewijania przy 1440, 1366, 390 i 320.
4. Lighthouse mobile, 3 pomiary przed i po: mediana nie niższa niż przed zmianą (teraz 98–100), CLS 0.
5. Zrzuty hero w obu stanach w 5 rozmiarach z etapu 1 porównaj z `plansze/hero-laptop.jpg`.
6. Klawiatura: przełącznik, pauza, rząd realizacji.
7. Długość strony na komputerze: cel ok. 9 000 px.
8. Jedna ocena wyglądu przez podagenta Opus (zrzuty 1440 i 390, najwyżej 8 uwag), poprawki, bez drugiej rundy.

## Koniec
Wpis w dzienniku `PROJEKT.md`, commit z `src/`, push na `main`, sprawdzenie podglądu. Mateo dostaje klikalny link z tokenem i krótką listę zmian. Token jest w czacie Mateo, a w repo tylko skrót. Gdy Mateo go nie podał w poleceniu, poproś o niego; nie twórz nowego.
