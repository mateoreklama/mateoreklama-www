# mateoreklama-www

Nowa strona mateoreklama.pl (statyczny HTML, koncepcja B „Włącznik”).

- Stan, decyzje i bramka: `PROJEKT.md`. Zasady pracy: `CLAUDE.md`, `WYGLAD.md`.
- Treść: `projekt/strona.json`; sekcje: `projekt/sekcje/`; kierunek: `kierunki/wlacznik.css`.
- Budowa: `python3 silnik/obrazy.py` → `php silnik/build.php`. Nie edytuj `src/` ręcznie.
- Kontrola: `python3 tools/check_site.py src`.
- Podgląd: Vercel (katalog `src`). VPS tylko na wyraźne „publikuj”.
