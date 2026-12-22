# Katalog sekcji

Katalog to sam folder `sekcje/`: każda sekcja to `<id>.php` (HTML, dane opisane w nagłówku pliku) i `<id>.css`. Strona główna: min. 4 różne kompozycje, nigdy dwóch tych samych pod rząd; „kafelki z ikonami” najwyżej raz; numerowane listy najwyżej w jednej sekcji. Podstrona używa innych kompozycji niż strona główna.

Sekcje są gotowymi klockami, nie wzorem wyglądu: kolory biorą z tokenów kierunku (`--tlo`, `--tekst`, `--akcent`), więc ta sama sekcja wygląda inaczej w innym kierunku, ale układ wciąż jest rozpoznawalny. Gdy branża potrzebuje innej kompozycji, napisz nową sekcję (`sekcje/<id>.php` + `.css`) zamiast naginać istniejącą, a po akceptacji wyglądu zostaw ją w starterze.

Zasada jakości: każda sekcja ma jeden wątek, mieści się w ekranie laptopa (1440×900), ma własną kompozycję i własny rytm odstępów. Przewijane poziomo listy: palec natywnie, mysz przez przeciąganie i strzałki (wzorzec `oferta-pasmo`, `main.js`).

## Spis (2026-12-20, nazwy od funkcji, nie od branży)
Hero: `hero-foto` (zdjęcie na całą szerokość), `hero-paski` (rząd rozwijanych pasków-zdjęć), `hero-przelacznik` (zdjęcie zmieniane wyborem etapu lub wariantu, bez JS).
Treść i rytm: `zdanie-duze`, `luk-intro`, `pasek-hasel` (pętla), `tekst`.
Oferta: `oferta-pasmo` (pas przewijany), `oferta-wiersze`, `bento-oferta`, `karty-wysokie`, `grupy-uslug`, `lista-cen`, `karta-cennik`.
Proces i zasady: `etapy-sticky`, `kroki-linia`, `zasady-siatka`, `zasady-slupy`.
Zakres: `zakres-split`, `zakres-tabela`. Porównanie: `przed-po`.
Realizacje: `realizacje-mozaika` (filtr), `realizacje-siatka`.
Podstrony: `naglowek-pod`, `usluga-hero`, `usluga-plakat`, `uslugi-chipy`, `uslugi-linki`.
Kontakt i zakończenie: `kontakt-numer`, `kontakt-formularz` (parametr `etykieta` pod branżę), `kontakt-kolor`, `kontakt-panele`, `final-telefon`, `faq`.
Sekcja ma neutralną nazwę i treść z danych. Element branżowy (np. rzut mieszkania) piszesz w projekcie jako nową sekcję i do startera wraca tylko jego mechanika pod neutralną nazwą.
