# STAN: etap 1 wg planu v1 (z wtyczką)

Uwaga: w trakcie pracy na `propozycja-elementor` pojawił się plan v2 (bez wtyczki). Ta gałąź to wersja v1, niescalona.

**Zrobione: etap 1** (wtyczka, nagłówek, hero, stopka). Test w próbnym WP 7.2 + Elementor 4.4.4: układ, fonty, kolory i teksty zgodne z oryginałem na 1440-320, Chromium i WebKit, axe 0, bez błędów w konsoli.

**Następny krok:** decyzja Mateo: etap 1 od nowa wg v2 (zalecane) czy dalej wtyczka.

**Decyzje:**
- na żywo strona ma mieć szablon „Elementor pełna szerokość”, nie Canvas
- nagłówek i stopka: Theme Builder; bez Pro test wstawia je mu-pluginem (Theme Builder niesprawdzony)
- /strony-html/ prowadzi na odprojektudorealizacji.pl
- mateoreklama.pl: nic nie zmienione

**Pliki:** `buduj.py` (generuje CSS, JS, JSON, ZIP; nie edytować wyników), `zrodla/adapter.css`, `mateo-wlacznik/`, `*.json`, `test.py`, `porownaj.py`.
