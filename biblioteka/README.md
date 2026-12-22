> **Starter v3 (2026-11-30):** działające sekcje są teraz w `sekcje/` (PHP + CSS), kierunki w `kierunki/`, standard w `WYGLAD.md`. Ten katalog zostaje jako źródło fontów i odciski do testu podobieństwa. Stare przykłady (Studio Lumi, stary starter, kierunki z gotowymi paletami) usunięte 2026-12-07 i nie wracają.

# Biblioteka: jak zrobić stronę, która nie wygląda jak szablon

Starter (`src/`) to szkielet techniczny: head, CSP, menu, stopka, formularz, kontrole. **Nie jest wzorem wyglądu.**
Wygląd i układ każdej nowej strony powstaje z tej biblioteki w kroku „Kierunek wizualny” (patrz `CLAUDE.md`, krok 2).

## Zawartość
| Plik / katalog | Do czego |
|-|-|
| `kierunki.md` | jak powstaje kierunek z briefu branży i które fonty są dozwolone; gotowych palet nie ma |
| `sekcje.md` | zasady doboru sekcji z folderu `sekcje/` (min. 4 różne na stronie głównej) |
| `efekty.md` | efekty CSS bez bibliotek (ruch słów, oś czasu, numery, gradientowa ramka, marquee, warstwowe cienie) z gotowymi fragmentami |
| `fonty/` | pula 7 fontów variable woff2 (latin + latin-ext, licencja OFL): Onest, Space Grotesk, Hanken Grotesk, Schibsted Grotesk, Epilogue, Plus Jakarta Sans, Instrument Sans. Kopiujesz do `src/assets/fonts/` tylko użyte |
| `ikony/` | Phosphor Icons 2.1 (MIT, `LICENSE-phosphor.txt`): 1512 ikon w 6 stylach, spakowane `phosphor-<styl>.json.gz`. W sekcjach `ikona('nazwa')` / `ik($nazwa)` z `silnik/lib.php`, styl z `strona.json` → `ikony.styl`. Nazwy na phosphoricons.com. Do strony trafia tylko inline SVG użytych ikon |
| `odciski/` | zrzuty HTML wcześniejszych stron wyłącznie do testu podobieństwa (`tools/podobienstwo.py`): wzorów wyglądu nie dają, służą do wykrycia, że nowa strona je przypomina |

## Kolejność
1. `inspiracje-www` (8–12 stron z branży z ostatnich 60 dni), wybierz 3 i zapisz w `PROJEKT.md`, co z nich bierzesz jako zasadę.
2. Ułóż kierunek z briefu branży (`kierunki.md`) i zapisz go w `PROJEKT.md`.
3. Ułóż stronę główną z min. 4 różnych kompozycji z `sekcje/`; podstrony projektuj osobno (inne układy niż strona główna).
4. Dobierz efekty z `efekty.md` / `efekty-www` i nowe techniki natywne (`WYGLAD.md` sekcje 7 i 11): min. 3 na stronę, bez górnego limitu, najwyżej 1 mocny naraz w kadrze.
5. Po zrzucie: `python3 tools/podobienstwo.py src/index.html`. Powyżej 50% wspólnych klas z odciskiem albo domyślne fonty startera = zmień układ.
6. Dopiero potem kontrole z `CLAUDE.md` (check_site, html-validate, axe).
