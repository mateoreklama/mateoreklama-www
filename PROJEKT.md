# PROJEKT: nowa mateoreklama.pl (koncepcja B „Włącznik”)

## Dane
MATEOREKLAMA, Łódź, od 2009. Tel. +48 507 513 486, biuro@mateoreklama.pl, NIP 7262505785,
Al. Tadeusza Kościuszki 101, 90-441 Łódź (praca zdalna, spotkania po umówieniu). FB i IG: mateoreklama.
Miasto SEO: Łódź; montaż i oklejanie: Łódź i okolice (Pabianice, Zgierz). Ceny netto z kart cennika.
Projekt graficzny 5–7 dni roboczych. Kopie zapasowe tylko w pakietach Opiekun i Konsjerż.

## Kierunek wizualny
Teza: kaseton nocą, który zapala się na oczach klienta; światło prowadzi przez całą stronę.
Archivo 800 (szerokość 125%) + Familjen Grotesk, logo Bebas Neue, ikony Phosphor fill. Jeden przycisk „Wyceń projekt”.
Specyfikacja i prototyp: gałąź `propozycja-mateoreklama`, `propozycje/mateoreklama/` w mateo-static-starter.
Teksty: zatwierdzone w czacie „Audyt SEO mateoreklama.pl” (etap 2), źródło w `projekt/strona.json`.

## Podstrony
Komplet: 39 stron (oferta, usługi, cennik, pakiety, o nas, kontakt, brief, FAQ, polityka, dziękujemy, realizacje + 23 strony realizacji).
Treść stron innych niż główna i montaż pochodzi ze starej strony i czeka na akceptację Mateo.
Zatwierdzone wcześniej: „Tworzenie stron internetowych”.
Poprawione względem starej: staż „od 2009”, kopie zapasowe tylko Opiekun i Konsjerż, grafika 5–7 dni, logo z księgą 1230 zł brutto.
6 FAQ: usługi, cennik, pakiety, oferta. Bez FAQ: o nas, kontakt, brief, realizacje, polityka (strony pomocnicze).

## Formularze (tylko VPS)
`statyczne/kontakt.php` (antyspam z odprojektudorealizacji.pl) + `statyczne/_form/phpmailer`.
Na serwerze trzeba ręcznie utworzyć `public_html/_form/config.php` wg `statyczne/config.example.php`. Hasła nie trzymamy w repo.
Na podglądzie Vercel formularz nie wysyła i pokazuje adres e-mail. Test lokalny z atrapą SMTP: 3/3 wysłane.

## Bramka przed linkiem (23.12.2026)
1–2. Inspiracje i koncepcja: B wybrana przez Mateo 23.12.
3. Hero na zrzutach 1440 i 390: ok.
4. check_site 0 błędów, html-validate ok, axe 0, menu w Chromium i WebKit, brak poziomego przewijania 320–1440.
5. Hallmark sloplint: poprawiony numer w stopce przy reduced motion; 19, 48, 56 uchylone w stemplu; reszta stylistyczna.
6. Krytyka (Opus): 31/40, po poprawkach 34/40, 0 P0/P1; projekt 8, kreatywność 8.
7. Lighthouse mobile ×3, pomiar lokalny: główna 100 (LCP 1,6 s, CLS 0), montaż 99 (LCP 2,1 s). SEO 69 tylko przez noindex.

Bramka całości (23.12, 39 stron): check_site 0, html-validate 0, axe 0, brak poziomego przewijania 320–1440.
Lighthouse lokalnie mobile: główna 98, realizacje 97 (LCP 2,6 s, lekko ponad 2,5), case 100, cennik 99; SEO obniżone tylko przez noindex.
Sloplint: tylko FAIL 19 (zakresy liczb) i 48 (uchylone). Krytyka Opus była tylko dla głównej i montażu.

## Odstępstwa od WYGLAD.md
Sekcje ciemne i jasne na przemian (24.12, Mateo: „pół na pół”; flaga `jasna` w strona.json, tokeny `.jasna` w kierunku); przypięta scena „Realizacje” wyższa niż ekran na komputerze (z założenia; scena „Strona też ma włącznik” usunięta 26.12).
Strona główna jest dłuższa (26.12, plan rozbudowy): doszły opieka i test „WordPress czy HTML”.

## Przed publikacją
Usunąć `noindex`; akceptacja polityki prywatności (nowa: bez cookies i Google Analytics); config SMTP; adresy; zdjęcia kasetonu, druku i oklejonego auta od Mateo;
zgoda na cytowanie opinii; Mateo sprawdza liczbę „28 opinii” w Google (wpisana na stałe w strona.json). VPS dopiero na „publikuj”.

## Dziennik
- 23.12.2026: budowa strony głównej i montażu wg koncepcji B; podgląd Vercel.
- 23.12.2026: projekt przeniesiony do repo mateoreklama/mateoreklama-www (gałąź main); teksty zaakceptowane przez Mateo.
- 23.12.2026: porządki w repo; zbudowane wszystkie podstrony i realizacje, formularze, podgląd Vercel.
- 23.12.2026: projekt WSTRZYMANY na prośbę Mateo. Wznowienie: poprawki i akceptacja tekstów podstron, potem punkty „Przed publikacją”. Podgląd https://mateoreklama-nowa-mateoreklamaldz.vercel.app jest publiczny (Vercel Authentication wyłączone, włączyć w ustawieniach projektu w razie potrzeby).
- 24.12.2026: projekt wznowiony. Za dużo czarnych sekcji → sekcje ciemne i jasne na przemian. Przepisane seo-mateo + humanizer: oferta, druk, grafika, obsługa, pakiety, cennik, O nas (nowe 6 FAQ), FAQ, kontakt, realizacje; bez zmian teksty zatwierdzone (główna, montaż, tworzenie stron). Kontrole: check_site 0, html-validate 0, axe 0, Lighthouse mobile główna 94–98 (mediana 97), oferta 100, cennik 99. Bramka SEO: otwarte tylko „brak obrazków” w usługach tekstowych i brak FAQ na stronach technicznych. Teksty czekają na akceptację.
- 25.12.2026: nowe realizacje (Mateo: stare „masakra”; wybrał koncepcję C, odrzucił A i B). Lista: `pd-galeria`, projekty: `pd-projekt` w kolorach klienta (tokeny `.kl-*`: t/i, t2/i2, t3/i3). Gotowe 3 projekty: Rajskie Manu, dr Irena Kopeć, Hair Studio Anna Pawlak (nowy adres). Pozostałe 21 stron ma jeszcze stary układ `pd-case`, czeka na uwagi Mateo; słabsze zostają w spisie z krótszym opisem. Zdjęcia `g-*`: Dysk Google i Instagram @mateoreklama (Mateo potwierdził Food Art, Studio Figura, da Vella, Drugie Dno i prace z Instagrama; Komandora, Punktu Aptecznego, Kamtechu i Maxifresh nie potwierdził, więc nie używamy). Źródłem treści jest teraz `projekt/strona.json`, dawnego skryptu pages.py nie uruchamiać. Kontrole: check_site 0, html-validate 0, axe 0, Lighthouse mobile: lista 99, Rajskie 100.
- 25.12.2026 (2): Mateo odrzucił galerię C i spis („słabo, chcę coś nietuzinkowego z efektem”). Lista realizacji to teraz `pd-slup`: spirala 33 plakatów 3D jak słup ogłoszeniowy, kręcona zwykłym przewijaniem, tło w kolorze klienta. Własny skrypt `projekt/sekcje/pd-slup.js` (bez bibliotek); generator ładuje `projekt/sekcje/<typ>.js` tylko na stronach z daną sekcją. Bez JS i przy ograniczonym ruchu: siatka plakatów. `pd-galeria` usunięta. Kadry 4:5: `s-*`. Lighthouse mobile lokalnie 97–98, dostępność 100, axe 0.
- 25.12.2026 (3): Mateo poprosił o 3 inne propozycje zamiast słupa. Gałąź `propozycja-realizacje`, strony robocze `/propozycja-1/` (billboard obrotowy), `/propozycja-2/` (odklejana folia, 12 prac), `/propozycja-3/` (stół do przesuwania). Sekcja `pd-rwz`. Po wyborze: zwycięzca na `/realizacje/`, reszta i strony robocze do usunięcia.
- 25.12.2026 (4): Mateo wybrał: folia dla 3 prac, potem stół. `/realizacje/` = `pd-folia`: okładka + Food Art, Studio Figura, Łódka Kids (pole `folia` w liście = punkt kadru na telefonie), zawijanie folii liczone w shaderze WebGL bez bibliotek; pod ostatnią folią stół z 33 pracami i karta pracy (dane z sekcji projektu w strona.json, dla prac bez strony pole `tekst`). Folia i zdjęcia ładują się przy pierwszym ruchu lub po 8 s. Bez WebGL: sam stół; bez JS / reduced motion: siatka. Usunięte: `pd-slup`, `pd-rwz`, strony `/propozycja-*`. Lighthouse mobile lokalnie 100/100, axe 0. Do zrobienia: 21 stron projektów w starym `pd-case`.
- 25.12.2026 (5): Mateo zaakceptował folię, stół i kartę pracy. 21 stron projektów przebuduje Sonnet w nowym czacie wg `PLAN-PROJEKTY.md`. Doszło `tools/podglad.py` (serwer z CSP i plansza zrzutów).
- 25.12.2026 (6): 21 stron projektów w nowym układzie `pd-strona` (układy: bok, dol, telefony, foto) wg `PLAN-PROJEKTY.md`; `pd-case` usunięta. Zmiany względem planu: drugi ton liczony w `oklab` (w `oklch` brązy i czerwienie szły w fiolet), 4 powtarzające H1 leady przepisane (Pole pod Namiotem, Fizjopelmedic, Studio Mebel, Vorster), Damac bez zrzutu z błędem 404. Po ocenie Opusa: szerokie kadry, większe telefony, zakres w 2 kolumnach. Naprawione czytelne menu mobilne na `/realizacje/`. Kontrole: check_site 0, html-validate 0, axe 0, bez przewijania w poziomie (1440, 1366, 390, 320), Lighthouse mobile lokalnie z gzip: WoodWik 97, Pole 98, Medi-Protect 100, dostępność 100, CLS 0. Otwarte: zrzuty Urban Party na telefonie mają okienko „Zapraszamy do sklepu” (do zrobienia na nowo).
- 26.12.2026: przegląd całej strony i porównanie ze starą (wszystkie adresy są, brakuje `/wycena/` i 404). Mateo: menu mobilne z ofertą i social mediami, pełne sekcje w ofercie, strony HTML (odprojektudorealizacji.pl) bez cen, pakiety na głównej, ceny na żółtej metce zamiast brązu, „WordPress czy HTML” i brief krok po kroku. Plan: `PLAN-ROZBUDOWA.md`, 3 wersje menu: `plany/menu-3-wersje.html`.
- 26.12.2026 (2): wykonany `PLAN-ROZBUDOWA.md`: menu w wersji 3, pełna oferta, `/strony-html/`, `/wycena/` i 404, metki cen, opieka i test „WordPress czy HTML” na głównej, brief w 5 krokach, nagłówki podstron, brakujące treści. Po ocenie Opusa: znaki na jasnym tle w kolorze tekstu, wyprostowany quiz, odbarwione tło hero i poświata (bez brązu), ciemne FAQ na tle ściany, przycięcia zdjęć. Pasek skrótów na ofercie został (z planu). Kontrole: check_site 0, html-validate 0, axe 0, bez przewijania w bok (1440–320), Lighthouse mobile 98–100 / dostępność 100 / CLS 0. Nic na VPS; nowe pola briefu w `kontakt.php` zaczną działać po wdrożeniu.
- 26.12.2026 (3): nowe zrzuty Urban Party z żywej strony, bez okienka „Zapraszamy do sklepu” (komputer, 3 telefony: główna, sklep, food trucki, plakat 4:5 na stole). Dół zrzutu z licznikami przycięty, bo na stronie klienta brakuje w nim ikon; kadry przesunięte na 54 i 90%. Usunięta nieużywana miniatura `-t`.
- 26.12.2026 (4): nowe zrzuty Damac (dłuższy zrzut komputerowy ze zdjęciami z budowy, drugi telefon bez podstrony z nachodzącą ikoną) i Pura Vida (pierwszy ekran z hasłem). Usunięte 20 nieużywanych zdjęć z `projekt/zdjecia` (miniatury `-t`, trzy zrzuty `-m3`, `g-rajskie-dlugi`) razem z plikami webp; zostały w historii gita. Do zrobienia: zdjęcia druku i oklejonego auta oraz fakty do opisów realizacji od Mateo.
- 26.12.2026 (5): nagłówek zawsze czarny (Mateo). Do druku, montażu i oferty dodane zdjęcia i projekt z Dysku Google: szyld Sakura (post IG), kaseton Gronowalski, napisy Mapa Travel, ulotka Łódka Optyk Kids. Mateo potwierdził Gronowalskiego i ulotkę Łódka, Mapa Travel usunięte na jego prośbę; świecący szyld na głównej zostaje.
- 26.12.2026 (6): podgląd Vercel zamknięty (Mateo): wejście tylko przez ?podglad=TOKEN, src/middleware.js z generatora, w repo sam skrót (projekt/podglad.sha256). Nowy token = nowy skrót. Na VPS plik nie jedzie.
- 26.12.2026 (7): przegląd strony głównej i `PLAN-GLOWNA.md` dla Sonneta (hero: szyld na zmianę z laptopem i telefonem, bez sceny „Strona też ma włącznik”, realizacje pół na pół, test HTML/WordPress za opieką). Szkice w `plansze/`.
- 26.12.2026 (8): wykonany `PLAN-GLOWNA.md`: hero szyld na zmianę z laptopem i telefonem (przełącznik i pauza), bez sceny „Strona też ma włącznik”, nowe usługi, 8 realizacji pół na pół, kontakt prowadzi do `/kontakt/`, drobne poprawki. Po ocenie Opusa: linie między usługami, wyrównana opieka i start rzędu realizacji, bez podkreśleń nowych linków. Zmiany względem planu: „Co włączamy” na jasnym tle (bez tego hero i usługi byłyby dwiema ciemnymi sekcjami obok siebie), więc podświetlony wiersz to żółte pole pod nazwą; pod realizacjami tekst „naszych klientów” (region nie wszystkich firm potwierdzony). `silnik/og.py` nie działa (czyta fonty w cudzysłowach, a kierunek ich nie ma), og.jpg bez zmian, bo szyld i H1 te same. Kontrole: check_site 0, html-validate 0, axe 0, Lighthouse mobile lokalnie 100 (przed 99), CLS 0, ok. 9000 px na komputerze. Nic na VPS.
- 26.12.2026 (9): hero po uwagach Mateo: mockup jak w „Naszych Realizacjach” na social (okno przeglądarki i telefon) zamiast laptopa; strony rajskie.com.pl, woodwik.pl, fizjopelmedic.pl (świeży zrzut `h-fizjopelmedic`); na telefonie przełącznik w jednym rzędzie z „Wyceń projekt”, pauza nad nagłówkiem; układ 544–960 px bez dziury; `og.jpg` jest aktualny, `og.py` przestarzały (nie uruchamiać, nadpisałby favicon).
- 26.12.2026 (10): w hero „W internecie” okno strony prawie na całą szerokość, telefon nasunięty do środka, całość niżej; w tle dwie lampy, poświata i linia światła (CSS, wyłączony ruch przy reduced motion).
- 26.12.2026 (11): lampy i snopy z góry usunięte (Mateo: tandetne), zostaje poświata i linia; telefon większy i niżej, okno strony wyżej.
- 26.12.2026 (12): na telefonie ekran i telefon w hero podniesione pod nagłówek, żeby nie nachodziły na przycisk pauzy (uwaga Mateo); na wąskich ekranach mniejszy h1.
- 26.12.2026 (10): nowe realizacje ze zdjęć od Mateo. Własne strony `pd-strona` (foto): Lukas Serwis, RW Project (tablica zamazana), Studio Anneloes, Food Art; na liście też CO\WALK Hub i druk „Okulary kalejdoskopowe”. Układ foto przyjmuje dowolną liczbę zdjęć (`dalej`) i kadr hero (`poz`).
- 27.12.2026: na „Montaż reklam i oklejanie” sekcja „Auta, które okleiliśmy” (RW Project, Lukas Serwis), prośba Mateo.
