# PLAN: menu, oferta, strony HTML, cennik, interakcje (26.12.2026)

Dla Sonneta w nowym czacie. Najpierw przeczytaj `CLAUDE.md`, `PROJEKT.md`, `WYGLAD.md`, potem ten plik.
Kierunek „Włącznik” zostaje. Nie projektuj od nowa i nie pytaj o rzeczy, które tu są. Zmiany w `projekt/`, `kierunki/`, `silnik/`, nigdy ręcznie w `src/`.
Praca na `main`, podgląd na Vercel. **Nic na VPS.** Nie uruchamiaj żadnego workflow.

## Decyzje Mateo
- Strony HTML: sekcje na głównej, w ofercie i na stronie o tworzeniu stron + osobna podstrona `/strony-html/`. Bez cen, z linkiem do odprojektudorealizacji.pl.
- Ceny na jasnym tle: czarny tekst na żółtej metce. Koniec z brązem.
- Interakcje: „WordPress czy HTML” (4 pytania) i brief krok po kroku. Kalkulatora z sumą i suwaka przed/po **nie robimy**.
- Menu na telefonie: numer wersji (1 Szyld, 2 Kafelki, 3 Lista) podaje Mateo w poleceniu. Brak numeru = jedno pytanie z trzema przyciskami, reszta planu idzie dalej.
- Strony www bez cen „od” (tylko brief). Kopie zapasowe tylko w pakietach Opiekun i Konsjerż. Staż: „od 2009 roku”.

## Co wykazał przegląd
Stara strona ma 14 stron i 23 realizacje. Nowa ma odpowiednik każdej z nich pod tym samym adresem, a dodatkowo Hair Studio. Brakuje:
1. Przekierowania `/wycena/` → `/wycena-strony-internetowej/` (na starej działa, linkuje do niego strona główna).
2. Strony 404 (`.htaccess` wskazuje `/404.html`, pliku nie ma).
3. Treści opisanych w etapie 6.

Wygląd i czytelność:
- Menu mobilne: 5 linków bez usług i bez social mediów. TikToka nie ma nigdzie.
- `/oferta/`: 5 krótkich wierszy, żadna usługa nie jest opisana ani pokazana.
- Strona główna nie mówi o pakietach opieki (jest tylko wiersz z ceną).
- Nagłówki Oferty, Cennika, Pakietów, O nas i Briefu to sam tekst z kreską, prawa połowa pusta.
- Pojedyncze karty spadają do drugiego rzędu: cennik (4+1, dwa razy), kroki na stronach www i grafiki (4+1), portfolio (4+2), paczki godzin (3 z 4).
- Druk, grafika i obsługa nie mają ani jednego zdjęcia.
- Brief: jeden długi formularz (na telefonie ok. 5300 px). Stara strona miała kroki z postępem.

## Etap 1. Menu, stopka, kolor, 404
**Dane w `projekt/strona.json`**
- `firma.same_as`: dopisz `https://www.tiktok.com/@mateoreklama` jako trzeci.
- `uslugi`: 6 pozycji, z polem `ikona` i `menu` (krótka nazwa):

| menu | ikona | adres |
|---|---|---|
| Strony WordPress | browser | /tworzenie-stron-internetowych/ |
| Strony HTML | code | /strony-html/ |
| Projekty graficzne | pen-nib | /projekty-graficzne-materialow-reklamowych/ |
| Druk reklam | printer | /druk-materialow-reklamowych/ |
| Szyldy i oklejanie | storefront | /montaz-reklam-i-oklejanie/ |
| Opieka WordPress | wrench | /pakiety-obsluga-wordpress/ |

`/strony-html/` powstaje w etapie 3, więc etapy 1–3 wypchnij razem (inaczej menu prowadzi do 404).

**Menu mobilne** (`projekt/naglowek.php`, style w `kierunki/wlacznik.css`)
- Wzór wszystkich trzech wersji z kodem HTML, CSS i JS: `plany/menu-3-wersje.html` (klasy `.a`, `.b`, `.c`). Przenieś wybraną, zamień nazwy klas na własne z prefiksem `mn-`, kolory na tokeny.
- Pełny ekran (`100dvh`), nad treścią, logo i X na wierzchu. Treść przewija się, gdy ekran jest niski (sprawdź 360×640 i 320×568; numer telefonu nie może wychodzić z przycisku).
- Obsługę otwierania ma już `statyczne/main.js` (`data-open`, Escape). Dodaj: blokadę przewijania strony pod menu, `inert` na `main` i stopce, powrót fokusu na przycisk, zamknięcie po powrocie na szeroki ekran (w JS jest 52.0625rem, w CSS 56.25rem: ujednolić do 56.3125rem).
- Na dole: numer telefonu i ikony Facebook, Instagram, TikTok (`aria-label`, pole min. 44 px).
- Aktywna strona zaznaczona, także podstrona usługi. Bez JS menu ma działać jako zwykła lista.
- Tło menu nieprzezroczyste i niezależne od koloru strony. Są reguły `body:has(.fl)` w `pd-folia.css` i `body:has(.ps-h)` w `pd-strona.css`, które zmieniają kolor nagłówka i `.nav`: sprawdź menu na `/realizacje/` i na jasnym oraz ciemnym projekcie.

**Menu na komputerze**: „Oferta” dostaje panel z 6 usługami (ikona, nazwa, jedno zdanie). Otwiera się po najechaniu i po kliknięciu strzałki, działa z klawiatury. W `baza.css` i `main.js` jest gotowa mechanika `nav__dd` (`nav-uslugi`). „Oferta” zostaje linkiem do `/oferta/`.

**Stopka i kontakt**: TikTok w `projekt/stopka.php`; ikony social w `/kontakt/` obok telefonu.

**Kolor**: w `.jasna` zmień `--z-tusz` z brązu na `var(--tekst-1)`. To usuwa brąz z linków, etykiet, tabel i nagłówków briefu. Potem:
- ceny (`.ce-c b`, ceny w `wl-firma`, `pd-pakiety`): metka, czyli czarny tekst na `--z`, zaokrąglony lewy bok i dziurka jak w metce (`radial-gradient`), bez obracania. Na ciemnym tle ta sama metka, żeby ceny wszędzie wyglądały tak samo.
- linki `.lk` na jasnym: czarny tekst, strzałka w żółtym kółku;
- numery `01`, `02` na jasnym tle są bladożółte (sekcja „Co robimy przy Twojej stronie?”): mają być czarne, kontrast min. 4,5:1.
- Szukaj resztek: `grep -rn "z-tusz\|oklch(48% .1 72)" kierunki projekt`.

**404**: strona z kluczem `blad404` (generator już ją rozpoznaje i pomija w mapie), plik `404.html`. Zgaszony szyld „Tu nic nie świeci”, linki: strona główna, oferta, realizacje, kontakt.
**Przekierowania 301**: `/wycena/` → `/wycena-strony-internetowej/`, w źródle `.htaccess` (znajdź je: `grep -rn "ZASLEPKA-MARKER" silnik baza statyczne tools`) i w generowanym `vercel.json`, żeby dało się sprawdzić na podglądzie.

## Etap 2. Oferta
Nowa sekcja `pd-usluga`, zamiast `pd-rzedy`: 6 dużych sekcji, każda z `id`, własnym H2, 2 zdaniami, 3 konkretami, obrazem i dwoma linkami. Pod hero pasek skrótów do sekcji (6 pigułek, na telefonie przewijany w bok).
Układy na zmianę: obraz z prawej, z lewej, na całą szerokość, i inny element graficzny w każdej. Tła na przemian jasne i ciemne, każda sekcja mieści się w 1440×900.

| id | H2 | Tekst | Konkrety | Linki | Obraz |
|---|---|---|---|---|---|
| strony-wordpress | Strony i sklepy na WordPressie | Dla firm, które chcą same zmieniać treści albo sprzedawać w internecie. Budujemy na WordPressie, Elementorze PRO i WooCommerce. | Panel do samodzielnej edycji · Sklep z płatnościami · Gotowe od 14 dni | Tworzenie stron → `/tworzenie-stron-internetowych/`; Brief → `/wycena-strony-internetowej/` | zrzut `woodwik-desk` w ramce okna |
| strony-html | Strony HTML bez obsługi | Dla firm, które nie mają czasu zajmować się stroną. Nie ma w niej wtyczek ani aktualizacji, a zmiany wprowadzamy my. | Szybka na telefonie · Bez aktualizacji · Zmiany po jednym mailu | Strony HTML → `/strony-html/`; odprojektudorealizacji.pl | zrzut wzoru w ramce telefonu |
| projekty-graficzne | Projekty graficzne | Logo, wizytówki, ulotki, menu i grafiki do internetu. Pliki dostajesz gotowe do druku. | Logo od 400 zł netto · 2 rundy poprawek · Zwykle 5–7 dni roboczych | Projekty → strona; Cennik → `/cennik-projekty-graficzne/` | `g-rajskie-menu`, `g-zolka-voucher` ułożone jak na biurku |
| druk | Druk materiałów reklamowych | Od wizytówki po baner i folię na szybę. Dobieramy technologię i materiał do miejsca, w którym reklama będzie wisieć. | Offset i cyfra · Wielki format · Plik sprawdzony przed drukiem | Druk → strona; Zapytaj o wycenę → `/kontakt/` | arkusz ze znacznikami cięcia i paskiem CMYK w CSS/SVG |
| montaz | Szyldy, oklejanie i montaż | Kasetony, tablice, litery i folie na witryny oraz samochody. Projekt, wykonanie i montaż w jednym miejscu. | Łódź, Pabianice, Zgierz · Witryny i auta · Folia trzyma od 5 do 10 lat | Montaż → strona; Wyślij zdjęcie → `/kontakt/` | `taniej-auto-front`, na całą szerokość |
| opieka-wordpress | Opieka nad WordPressem | Aktualizujemy WordPressa i wtyczki, a w wyższych pakietach wprowadzamy też zmiany na stronie. Umowa jest miesięczna. | Od 60 zł netto miesięcznie · 4 pakiety · Godziny bez abonamentu | Pakiety → `/pakiety-obsluga-wordpress/`; Zakres → `/obsluga-stron-internetowych-wordpress/` | 4 włączniki z nazwami pakietów, zapalane po kolei |

Po ostatniej sekcji: `pd-wybor` (etap 3), FAQ, kontakt. Usuń `pd-rzedy`, jeśli nic go już nie używa.

## Etap 3. Strony HTML i „WordPress czy HTML”
### Sekcja `pd-wybor` (wspólna)
4 pytania z dużymi przyciskami, jedno na ekranie, wynik od razu. Vanilla JS w `pd-wybor.js`, bez zapisu danych. Bez JS: zwykłe porównanie w dwóch kolumnach.

1. Jak często zmieniasz treści na stronie? — Kilka razy w roku (H) / Co tydzień lub częściej (W)
2. Kto ma wprowadzać zmiany? — Wolę zlecić (H) / Chcę robić to sam (W)
3. Będziesz sprzedawać przez stronę? — Nie (H) / Tak, chcę mieć sklep (W, przesądza o wyniku)
4. Masz czas pilnować aktualizacji? — Nie (H) / Tak albo zlecę opiekę (W)

Wynik: sklep = WordPress. Inaczej wygrywa większość, remis = WordPress z pakietem opieki.
- **WordPress**: „WordPress będzie lepszy. Sam dodasz produkty, wpisy i zdjęcia.” Przyciski: brief, pakiety opieki.
- **HTML**: „Wystarczy strona HTML. Nic nie aktualizujesz, a zmiany wprowadzamy za Ciebie.” Przyciski: `/strony-html/`, odprojektudorealizacji.pl.
- Motyw: włącznik z dwiema pozycjami, który przeskakuje na wynik. Wynik w `aria-live="polite"`, przycisk „Jeszcze raz”.

Nagłówek H2 na każdej stronie inny: główna „WordPress czy HTML?”, oferta „Która strona pasuje do Twojej firmy?”, tworzenie stron „Nie masz czasu na obsługę strony?”, strony HTML „Sprawdź, czy HTML Ci wystarczy”.

### Podstrona `/strony-html/`
Title: `Strona HTML czy WordPress? Łódź | MATEOREKLAMA`. Fraza główna „strona HTML dla firmy”, nie powielaj title i opisów z odprojektudorealizacji.pl. Własny description, breadcrumb, JSON-LD (Service, FAQPage). Teksty przez `seo-mateo`, potem `humanizer`.

1. Hero, H1 „Strona HTML dla firmy, która nie ma na nią czasu”. Przyciski: „Zobacz odprojektudorealizacji.pl” i „Zapytaj o stronę” (`/kontakt/`).
2. Dla kogo: firmy usługowe, gabinety, salony, warsztaty, restauracje; treści zmieniają się kilka razy w roku.
3. Co dostajesz: szybkie otwieranie na telefonie, brak wtyczek i panelu logowania (mniej miejsc do włamania), teksty i dane pod Google, polityka prywatności, brak banera cookies w wersji podstawowej.
4. Porównanie HTML i WordPress (tabela, na telefonie dwie karty): aktualizacje, wtyczki, kto zmienia treści, sklep, blog, szybkość.
5. `pd-wybor`.
6. Jak to idzie: krótki opis, projekt w 1–2 dni robocze, poprawki, publikacja. Terminy: od 3 dni roboczych dla jednej strony do 10 dla rozbudowanej, od otrzymania materiałów.
7. Przykłady: 3 wzory z odprojektudorealizacji.pl z podpisem „Przykładowy wzór, firma fikcyjna” i prawdziwa realizacja jarkam.pl. Linki do `/demo/...` i `/realizacja-jarkam-pl`.
8. FAQ, 6 pytań: czy zmienię coś sam; ile trwa zmiana; czy HTML ma sklep; czy strona będzie w Google; czy da się przenieść WordPressa; czym jest odprojektudorealizacji.pl (nasza marka do stron HTML).
9. Kontakt.

**Zasady:** żadnych cen stron HTML nigdzie na mateoreklama.pl, także w FAQ, JSON-LD i na zrzutach (we wzorach sprawdź, czy kadr nie pokazuje cennika pakietów). Bez „nigdy się nie zepsuje” i „100% bezpieczna”. Fakty tylko z tego planu i z odprojektudorealizacji.pl.
**Obrazy wzorów:** repo `mateoreklama/mateoreklama-odprojektudorealizacji-www`, tylko odczyt, `src/assets/img/wzory/`: `cwikla-rozbudowana`, `calowka-rozbudowana`, `swit-rozbudowana`; jarkam: `assets/img/realizacje/`. Skopiuj do `projekt/zdjecia/` i przepuść przez `silnik/obrazy.py`.

### Pozostałe miejsca
- `/tworzenie-stron-internetowych/`: `pd-wybor` po sekcji „Jaka strona będzie dla Ciebie dobra?”.
- `/faq/`: grupa „Pytania o strony HTML”, 6 pytań innych niż na podstronie lub krótszych.
- `llms.txt`, mapa strony i linki wewnętrzne.

## Etap 4. Strona główna
Kolejność i tło: hero (ciemne), „Strona też ma włącznik” (jasne), „Co włączamy” (ciemne), **WordPress czy HTML** (jasne), Realizacje (ciemne), Opinie (żółte), **Opieka nad WordPressem** (ciemne), O agencji (jasne), Współpraca (ciemne), FAQ (jasne), Kontakt (ciemne).

- „Co włączamy”: dodaj „Opieka” → `/pakiety-obsluga-wordpress/`, „Aktualizacje i zmiany na stronie. Od 60 zł netto miesięcznie.” Przewijanie zapala wiersze, sprawdź czas przy 6 pozycjach.
- Nowa sekcja `wl-opieka`, H2 „Masz stronę na WordPressie? Zajmiemy się nią.” 4 pakiety jako włączniki na tablicy: Dozorca 60 zł, Strażnik 169 zł, Opiekun 299 zł (najchętniej wybierany), Konsjerż 489 zł, netto za miesiąc. Klik zapala włącznik i pokazuje, co jest w pakiecie. Domyślnie Opiekun. Bez JS widać wszystkie cztery. Dane bierz z sekcji `pd-pakiety` w `strona.json`, nie wpisuj drugi raz. Link „Porównaj pakiety”.
- Po zmianie sekcji Realizacje na ciemną sprawdź czytelność podpisów i ramek.
- Dwie dodane sekcje wydłużają stronę: zapisz to w „Odstępstwa od WYGLAD.md”.

## Etap 5. Brief krok po kroku i nagłówki podstron
**Brief** (`pd-form`, `form: brief`): te same pola i nazwy, 5 kroków z istniejących nagłówków. Pasek postępu „Krok 2 z 5”, przyciski Wstecz i Dalej, walidacja kroku przed przejściem, fokus na nagłówku kroku, odpowiedzi zostają przy cofaniu, na końcu podsumowanie. Bez JS cały formularz jak teraz. Nie zmieniaj `kontakt.php` poza dopisaniem nowych pól.
Dodaj pola ze starego briefu: „Strony, które Ci się podobają” oraz „Kto będzie zmieniał treści?” (Ja lub mój zespół / MATEOREKLAMA / Jeszcze nie wiem). Przy odpowiedzi MATEOREKLAMA krótka podpowiedź z linkiem do `/strony-html/`.

**Nagłówki** (nowe warianty `pd-glowa`, prawa strona przestaje być pusta):
- Oferta: 6 małych szyldów, zapalają się po kolei, każdy to link do sekcji.
- Cennik: duża żółta metka „od 120 zł” na sznurku, lekko buja się raz.
- Pakiety: tablica z 4 włącznikami.
- O nas: `g-hair-szyld` i `taniej-auto-bok` w ramach kasetonu.
- Brief: 5 kroków jako zapalane lampki.

**Siatki**: 5 kart w cenniku ułóż 3+2 na pełną szerokość (dwie ostatnie szersze) albo 5 w rzędzie, gdy tekst się mieści; 5 kroków w jednym rzędzie na komputerze; portfolio 3+3; paczki godzin na pełną szerokość.
**Cennik**: pod hero pasek skrótów (Logo, Druk, Duży format i internet), na telefonie przewijany.
**Zdjęcia** z `projekt/zdjecia/`: grafika: `g-studio-figura` (znak), `g-rajskie-menu`; druk: `g-zolka-voucher`, `g-rajskie-menu` (wydruki); montaż: `g-kopec-kaseton`, `g-food-art`, `g-lodka-kids`. `g-rajskie-sniadania` i `g-*-www` to zrzuty stron, nie druk. Wolno użyć wyłącznie prac już potwierdzonych (lista w dzienniku `PROJEKT.md`). Gdy brakuje zdjęcia, grafika CSS/SVG, nie stock.
**Na dole każdej strony usługi**: „Zobacz też” z 2 pasującymi usługami.

## Etap 6. Treści ze starej strony, których brakuje
Krótko, przez `seo-mateo` i `humanizer`:
- Pakiety Opiekun i Konsjerż: usuwanie awarii w ramach godzin pakietu (w Konsjerżu poza kolejką). Też w tabeli.
- Druk: doradztwo, jaka technologia wyjdzie najtaniej; pakowanie i dostawa; pilne zlecenia (bez obiecywania terminu).
- Grafika: przykłady zastosowań: kampania sezonowa, nowy produkt, rebranding.
- Strony www: pomoc w wyborze hostingu, domeny i poczty.
Zdania „mamy własny park maszynowy” nie dodawaj bez potwierdzenia Mateo.

## Ruch
Zasady z `WYGLAD.md`, sekcja 7: `transform` i `opacity`, stan końcowy przy `prefers-reduced-motion`, nic nie miga w pętli, najwyżej jeden mocny efekt w kadrze. Efekt zapalania najwyżej 3 krótkie mignięcia na element.

## Kontrole (po etapach 1–3 i na końcu)
```bash
php silnik/build.php && python3 tools/check_site.py src
mkdir -p /tmp/tools && (cd /tmp/tools && npm i axe-core html-validate lighthouse)
/tmp/tools/node_modules/.bin/html-validate 'src/**/*.html'
python3 tools/axe_and_shots.py src /tmp/shots /tmp/tools/node_modules/axe-core/axe.min.js
python3 tools/podglad.py /tmp/a.jpg 1440 900 <adresy>
python3 tools/podglad.py /tmp/b.jpg 390 844 <adresy>
```
- Zero błędów. Brak przewijania w bok na 1440, 1366, 390, 320.
- axe także z otwartym menu mobilnym, z wynikiem `pd-wybor` i na każdym kroku briefu.
- Klawiatura: menu, panel Oferty, wybór, brief.
- Lighthouse mobile ×3 (mediana) z serwerem z kompresją gzip: główna, oferta, strony-html, brief. Wydajność min. 95, dostępność 100, CLS 0.
- `grep -rn "zł" src/strony-html/index.html` nie zwraca nic.
- Obejrzyj zrzuty każdej zmienionej strony na 1440 i 390. Nic brązowego.
- Jeden podagent Opus do oceny wyglądu (główna, oferta, strony-html, menu) po etapie 5; wprowadź jego uwagi raz.

## Zakończenie
Commity: etapy 1–3, 4, 5, 6. Każdy push na `main` tylko po czystych kontrolach. Wpis w dzienniku `PROJEKT.md`. Sprawdź podgląd: https://mateoreklama-nowa-mateoreklamaldz.vercel.app
Odpowiedź dla Mateo po polsku, krótko: klikalne linki do głównej, oferty, stron HTML, cennika i briefu oraz lista braków. Potem stop.

## Poza zakresem
VPS, `noindex`, SMTP, polityka prywatności, strony 24 projektów, folia i stół na `/realizacje/`, zmiany na odprojektudorealizacji.pl.
