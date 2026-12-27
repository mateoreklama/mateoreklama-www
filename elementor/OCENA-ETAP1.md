# Etap 2: ocena etapu 1 (Opus, 27.12.2026)
Poprawia Sonnet w `buduj.py`, `porownaj.py` i `test.py`, przed etapem 3. Pomiary: próbny WP, Elementor i Pro 4.4.4.
Wniosek: kierunek dobry, struktura zostaje. Najpierw punkty 1–6.

## A. Błędy do poprawy
1. **Skrypt hero nie startuje, gdy jest opóźniony.** Czeka na `DOMContentLoaded`. Uruchomiony po nim (sprawdzone) zostawia przełącznik ukryty. Dotyczy LiteSpeed „Delay JS” na żywej stronie i edytora (tam pole jest puste). Naprawa: `if (document.readyState === 'loading') addEventListener(...) else start()`. Tak samo każdy skrypt z etapu 3.
2. **Pauza na telefonie zasłania tekst.** 390 px: przycisk na x 291, y 720, w oryginale 311, 543 (nad H1). Pozycjonuje się od widżetu, nie od `.wl-tx`. Naprawa: `.wl-wybor` i `.wl-rz` na `position:static`, pozycja od `.wl-tx`, sprawdzić wynik pomiarem.
3. **Zdjęcia.** Wszystkie 10 ma `loading="lazy"`, także główne zdjęcie hero, bez `width`/`height`, `srcset` i `fetchpriority`. Telefon pobiera pliki 1600 i 1200 px oraz mockupy trzech stron naraz (oryginał: 800 i 480 px, tylko pierwsza strona). Naprawa: w etapie 4 podmieniać **adres i `id` załącznika**, wtedy WordPress doda wymiary i `srcset`; w teście wgrać zdjęcia do Biblioteki. Zdjęcie hero bez lazy i z `fetchpriority="high"`, ustawić `sizes`. Bez tego PageSpeed 90 jest zagrożony.
4. **Ciepły, brązowawy odcień prawej strony hero** (piksel 17,12,13 zamiast 12,14,17). Powód: `color-mix(in oklch, …)` na kolorach hex. Naprawa: wszędzie `in oklab` (sprawdzone: 12,14,17). Obowiązuje też w etapie 3.
5. **Światło szyldu.** Środek 255,234,187 zamiast 255,237,166, lewy brzeg 231,182,49 zamiast 247,186,42. Dobrać proporcje `.g1`, `.g3`, `.luna`, dalej z `--z`.
6. **Panel „Oferta” na komputerze:** jest 375 px za bardzo w lewo (x 368, ma być 743), y 65 zamiast 74, wysokość 294 zamiast 250. Tło `wlpanelj` zamiast `wljasny`, opisy 15 px/500 zamiast 14 px/400 i kolor `wltusz`.

## B. Drobne różnice 1:1
7. Pozycje menu 16 px zamiast 17 px (globalne ustawienie widżetu wygrywa z CSS).
8. Lead: zginęły twarde spacje („druk i&nbsp;oklejanie”, „2009&nbsp;roku”). Brać tekst z `projekt/strona.json`, nie wpisywać ręcznie. Tak samo „Montaż reklam i&nbsp;oklejanie” w stopce.
9. Pasek adresu w mockupie: pole 6 px za wysoko (4 px na telefonie), tło ma być białe. Świecąca linia pod mockupem ok. 12 px za nisko (8 px na telefonie).
10. Menu na telefonie: tło `wljasny`, telefon 181 zamiast 186 px szerokości, ikony społecznościowe w drugim rzędzie, linia pod „Kontakt”, przycisk menu 8 px w prawo i cieńsze kreski, strzałka „Oferta” jak w oryginale.
11. „Oferta” w telefonie zawsze rozwinięta, bez „−”: można zostawić, wszystkie pozycje mieszczą się na 844 px. Decyzja Mateo.

## C. Edycja w Elementorze
12. H1 klika się i edytuje poprawnie. Szyldu nie da się kliknąć: zasłaniają go mockupy, a trzy mockupy leżą na sobie z nałożonymi podpisami. Naprawa: w edytorze pokazać szyld i pod hero mockupy jeden obok drugiego (`body.elementor-editor-active selector`).
13. Wszystkie warstwy nazywają się „Container”. Dodać `_title` („Hero: szyld”, „Hero: teksty”, „Strona 1: Rajskie Manu”).
14. Nagłówek podglądany w edytorze strony jest rozsypany (sam szablon nagłówka otwiera się dobrze). Sprawdzić przyczynę, na stronie dla gości problemu nie ma.

## D. Dostępność i test
15. axe: brak `<main>` i link „przejdź do treści” bez celu. Kontener strony z `html_tag:"main"` i `id="content"` wokół sekcji albo ustawienie z motywu. Na żywej stronie jest child theme, więc sprawdzić też na szkicu.
16. Etykiety menu: `menu_name` „Menu główne”; „Menu Toggle” i „Open Oferta” po polsku przychodzą z tłumaczenia Pro, sprawdzić na szkicu.
17. `porownaj.py` przepuścił punkty 2, 4, 6, 7, 8. Dodać: pomiar z włączonym ruchem, kolory (hex po przeliczeniu), pozycje menu, panel „Oferta”, pauza, twarde spacje, średnia różnica pikseli.

## Dobre, nie ruszać
Wysokości sekcji, H1, przycisk, stopka, klawiatura i Esc, mysz w menu, WebKit, automatyczna zmiana, szyld bez JS, brak `#FFC937`, stare kolory kitu bez zmian, blokada przewijania pod menu.

## Pamiętać w etapie 4
- WordPress domyślnie nie przyjmuje SVG do Biblioteki: logo wgrać przez Elementora z włączonym przesyłaniem niefiltrowanych plików.
- Mega menu wymaga włączonej funkcji „Menu” (nested elements) w ustawieniach Elementora.
