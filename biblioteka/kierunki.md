# Brief wizualny z branży (zamiast gotowych kierunków)

Do 2026-12-07 stał tu katalog sześciu gotowych kierunków z paletami i fontami. Usunięty: kolejne strony dostawały z niego te same kolory (granat + limonka, Unbounded, Syne) i wyglądały jak poprzednie. Kierunek każdej strony powstaje od zera z briefu branży (skill `mateo-static-www`, sekcja 5a) i trafia do `kierunki/<nazwa>.css`.

## Jak powstaje kierunek
1. Wypisz 3–5 skojarzeń z branży klienta (materiały, narzędzia, miejsca, faktury, kolory pracy), nie z poprzednich stron.
2. Z nich wynika paleta (stonowana, jedna barwa dominująca, max ok. 0,12 chroma na dużych płaszczyznach), język kształtu (ostre, jeden duży róg, łuki, kropki), rodzaj zdjęć, podpis na pierwszym ekranie i stopka.
3. Sprawdź listę zajętych wyglądów (`WYGLAD.md`, sekcja 12) i wybierz inną rodzinę barw, inną parę fontów i inny kształt.
4. Zapisz brief w `PROJEKT.md` (blok „Kierunek wizualny”), potem pisz tokeny.

## Skojarzenia na start (nie palety)
| Branża | Od czego zacząć szukać |
|-|-|
| remonty, wykończenia | próbniki farb, tynk, beton, glina, plan mieszkania, linie fug |
| salon, beauty | wzorniki kolorów, narzędzia, odbicia, szkło, papier |
| gabinet | porcelana, papier recepty, światło dzienne, białe szafki |
| gastronomia | talerz, deska, menu kredą, para, ceramika |
| biuro, księgowość | papier w kratkę, segregatory, pieczątki, druk offsetowy |
| warsztat, auto | stal, chrom, olej, tablice rejestracyjne, oznaczenia na asfalcie |

## Fonty (`biblioteka/fonty/` jako skrót, dowolny font OFL przez `bash tools/dodaj_font.sh <nazwa>` do `projekt/fonty/`)
Space Grotesk, Hanken Grotesk, Schibsted Grotesk, Epilogue, Plus Jakarta Sans, Instrument Sans, Onest. Rozciągnięte i ozdobne kroje (Syne, Unbounded) usunięte. Zajęte jako display: Bricolage Grotesque (odprojektudorealizacji.pl), Hanken Grotesk (FUGA). Fontu display nie powtarzamy między stronami; para = display + tekst o innych proporcjach. Kopiujesz do `src/assets/fonts/` tylko użyte.

Pula siedmiu grotesków szybko się wyczerpuje przy zasadzie „display nie wraca”, więc po kolejny krój (szeryf, mono, rzeźbiony display; wąski tylko w dużych nagłówkach branż technicznych) sięgaj do fontsource; sprawdź polskie znaki (latin-ext) i proporcje cyfr.
