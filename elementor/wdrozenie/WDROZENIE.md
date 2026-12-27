# WDROŻENIE szkicu „Włącznik” na mateoreklama.pl (etap 4)

Dla Sonneta, w nowym czacie. Zastępuje kroki etapu 4 z `PLAN-ELEMENTOR.md`. Połączenie: konektor **WPVibe for WordPress** (`https://mateoreklama.pl`).
Wszystko jest zbudowane i sprawdzone. **Nie buduj strony od nowa, nie przepisuj JSON-ów przez czat, nie poprawiaj kodu instalatora.**

## Zakazy
- Nie zmieniaj strony głównej 3583, nagłówka 769, stopki 38, kitu 12 (poza dopisaniem „WŁ” przez instalator), menu, wtyczek, innych snippetów WPCode, LiteSpeed.
- Nie importuj `kit-wlacznik.zip` ani `kit-wlacznik-pelny.zip` na tej stronie: importer utworzyłby nowy aktywny kit zamiast 12.
- Nie używaj `angie/execute-php`, zapytań SQL zmieniających dane ani `angie/update-elementor-kit`.
- Nic nie publikuj. Publikacja to etap 5, po słowie „publikuj” od Mateo.

## Pliki
- `wdrozenie/wl-paczka.zip` (1,25 MB): 22 zdjęcia i ikony, 7 plików fontów, treść nagłówka, stopki i strony, 15 kolorów, 23 style.
- `wdrozenie/wpcode-instalator.txt`: kod do WPCode. MD5 `61f60026926f3190432f5747c94a8484`, `14021` bajtów.

## Co robi instalator
Przycisk w Kokpicie, tylko dla administratora. Zapisuje kopię ustawień, dopisuje „WŁ” na końcu list kitu 12, dodaje 3 fonty i zdjęcia z altami, tworzy **szkic** strony (noindex, title i description jak w 3583) oraz nagłówek i stopkę z warunkiem tylko na tę stronę. Porównuje stare ustawienia kitu i warunki innych szablonów z kopią; przy różnicy lub błędzie sam wszystko cofa. Przycisk „Cofnij i usuń nową stronę” kasuje tylko to, co dodał.

## Kroki
1. **Stan przed (tylko odczyt).** `site_info`; opcje `elementor_active_kit` = 12, `elementor_version` 4.4.x, brak opcji `wl_instalacja`. Zapisz `md5` z `_elementor_page_settings` kitu 12 i opcję `elementor_pro_theme_builder_conditions`. Zrób zrzuty 1440 i 390 (Playwright) stron `/`, `/kontakt/`, `/o-nas/`. Gdy przeglądarka nie dojdzie do strony, zapisz HTML przez curl.
2. **Mateo robi dwie rzeczy** (poproś jedną wiadomością i poczekaj): kopia zapasowa całej strony w panelu hostingu albo All-in-One WP Migration; wgranie `wl-paczka.zip` w Media > Dodaj plik (bez rozpakowywania). Wyślij mu ten plik.
3. **Snippet.** `code_snippet`, action `create`, tytuł „WŁ instalator strony Włącznik”, `code_type` php, `location` `admin_only`, treść z pliku co do znaku. Potem sprawdź: `db query "SELECT MD5(REPLACE(post_content,'\r','')) m, LENGTH(REPLACE(post_content,'\r','')) l FROM {prefix}posts WHERE ID=…"`. Musi wyjść MD5 z tego pliku. Różnica = zaktualizuj snippet poprawną treścią, nie włączaj.
4. **Mateo** włącza snippet (link `enable_url`), wchodzi w Kokpit i klika „Zainstaluj szkic strony” (do kilku minut, nie odświeżać).
5. **Raport.** `option get wl_raport`: `ok` true, 22 załączniki, 3 fonty, 2 szablony, „bez zmian” dwa razy. Gdy `ok` false, instalator wszystko cofnął: przekaż błąd Mateo, popraw przyczynę, nie obchodź jej.
6. **Kontrola starej strony.** Aktywny kit dalej 12, warunki 769 i 38 bez zmian, zrzuty z kroku 1 takie same (ruchome elementy i baner cookies pomiń).
7. **Kontrola nowej.** `run_ability` `elementor/create-preview-link` dla ID szkicu; adres tylko dla Ciebie, nie wysyłaj go Mateo. Otwórz go Playwrightem z `?LSCWP_CTRL=before_optm` i bez. Sprawdź 1440, 768, 390: fonty WL wczytane, nowy nagłówek i stopka, jeden H1, wysokości z tabeli w `PLAN-ELEMENTOR.md` punkt 8 (do 8 px), przypięte realizacje, zakładki, FAQ, test, konsola. Gdy podgląd nie pokazuje nagłówka, poproś Mateo o zrzut zalogowanego podglądu.
   Różnica tylko w wersji bez `before_optm` = winny LiteSpeed (UCSS, opóźnianie JS). Nie zmieniaj jego ustawień, zapisz to do etapu 5.
8. **Wyślij Mateo:** link do podglądu i do edycji (z `wl_raport`, działają po zalogowaniu), zrzuty 1440 i 390, listę różnic. Zaktualizuj `elementor/STAN.md`, commit na `propozycja-elementor`. **STOP.**

Snippet zostaje włączony do akceptacji, bo zawiera przycisk „Cofnij”.

## Czego nie dało się sprawdzić w próbie
Optymalizacja LiteSpeed (UCSS, opóźniony JS), baner CookieYes, wtyczka opinii, prawdziwy hosting. Stąd kroki 6 i 7.

## Etap 5 (osobno, po „publikuj”)
Jak w `PLAN-ELEMENTOR.md`. Dodatkowo: wyklucz stronę z UCSS w LiteSpeed, jeśli krok 7 to pokazał; stara 3583 zostaje jako kopia. Przed publikacją Mateo potwierdza „28 opinii w Google” i trzy cytaty.

## Gdy trzeba poprawić stronę przed wdrożeniem
`python3 elementor/buduj.py`, `python3 elementor/wdrozenie/paczka.py` (nowe sumy wpisz tutaj), `python3 elementor/wdrozenie/test_wdrozenie.py WYNIKI KATALOG/elementor-pro` (Pro w ZIP-ie od Mateo, nie do repo).
