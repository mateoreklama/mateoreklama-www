# STAN: Włącznik w Elementorze

**Zrobione: etap 1** (wtyczka, nagłówek, hero, stopka). Test w próbnym WP 7.2 + Elementor 4.4.4: układ, fonty, kolory i teksty zgodne z oryginałem na 1440-320, Chromium i WebKit, axe 0, bez błędów w konsoli.

**Następny krok:** po „ok” Mateo etap 2 (przegląd na Opusie), potem pozostałe 9 sekcji.

**Decyzje:**
- na żywo strona ma mieć szablon „Elementor pełna szerokość”, nie Canvas
- nagłówek i stopka: Theme Builder; bez Pro test wstawia je mu-pluginem (Theme Builder niesprawdzony)
- /strony-html/ prowadzi na odprojektudorealizacji.pl
- mateoreklama.pl: nic nie zmienione

**Pliki:** `buduj.py` (generuje CSS, JS, JSON, ZIP; nie edytować wyników), `zrodla/adapter.css`, `mateo-wlacznik/`, `*.json`, `test.py`, `porownaj.py`.
