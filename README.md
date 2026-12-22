# mateo-static-starter (v3)

Silnik i biblioteka tanich stron statycznych MATEOREKLAMA: czysty HTML/CSS/JS, bez CMS i zależności w przeglądarce.

| Katalog | Co |
|-|-|
| `WYGLAD.md` | standard wyglądu (linki bez podkreśleń, typografia, rytm, kompozycja, ruch) |
| `baza/baza.css` | wspólna baza: reset, typografia, tony sekcji, przyciski, nagłówek, stopka |
| `kierunki/` | kierunki wizualne: tokeny kolorów, fonty, kształty (tworzone per projekt) |
| `sekcje/` | biblioteka sekcji: `<id>.php` (HTML) + `<id>.css`; opis danych w nagłówku pliku PHP |
| `projekt/` | projekt klienta: `strona.json` (treść, SEO, układ stron z sekcji), `zdjecia/`, `logo.svg` |
| `silnik/` | `obrazy.py` (AVIF/WebP), `og.py` (OG i ikony), `build.php` (generator → `src/`) |
| `src/` | wynik generatora, publikowany na VPS (nie edytuj ręcznie) |
| `statyczne/` | `.htaccess` (szablon), `main.js`, `kontakt.php` |
| `biblioteka/` | fonty, kierunki opisowe, efekty, fonty i odciski do testu podobieństwa |
| `tools/` | kontrole: `check_site.py`, `axe_and_shots.py`, `podobienstwo.py`, `build_prod.sh` |

Nowy klient: skopiuj repo, podmień `projekt/` (treść, zdjęcia, logo), wybierz albo dopisz kierunek, ułóż strony z sekcji, potem `python3 silnik/obrazy.py && python3 silnik/og.py && php silnik/build.php` i kontrole z `CLAUDE.md`.
`projekt/` w repo to dane testowe silnika (neutralna Firma Przykładowa, kierunek `szkielet`), nie wzór do kopiowania: nowy projekt podmienia je w całości i ma własny kierunek, układ i stopkę.
