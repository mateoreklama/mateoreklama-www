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
Zbudowane: `/`, `/montaz-reklam-i-oklejanie/`. Reszta po poprawkach Mateo.
Niezbudowane adresy w podglądzie prowadzą na działającą stronę (`strona.json` → `niezbudowane`); usunąć po zbudowaniu.
Adresy obecnej strony zostają 1:1 (page-sitemap.xml i realizacja-sitemap.xml).

## Bramka przed linkiem (23.12.2026)
1–2. Inspiracje i koncepcja: B wybrana przez Mateo 23.12.
3. Hero na zrzutach 1440 i 390: ok.
4. check_site 0 błędów, html-validate ok, axe 0, menu w Chromium i WebKit, brak poziomego przewijania 320–1440.
5. Hallmark sloplint: poprawiony numer w stopce przy reduced motion; 19, 48, 56 uchylone w stemplu; reszta stylistyczna.
6. Krytyka (Opus): 31/40, po poprawkach 34/40, 0 P0/P1; projekt 8, kreatywność 8.
7. Lighthouse mobile ×3, pomiar lokalny: główna 100 (LCP 1,6 s, CLS 0), montaż 99 (LCP 2,1 s). SEO 69 tylko przez noindex.

## Odstępstwa od WYGLAD.md
Strona w całości ciemna; przypięte sceny „Strona też ma włącznik” i „Realizacje” wyższe niż ekran (z założenia).

## Przed publikacją
Usunąć `noindex`; polityka prywatności; 301/adresy; zdjęcia kasetonu, druku i oklejonego auta od Mateo;
zgoda na cytowanie opinii. VPS dopiero na „publikuj”.

## Dziennik
- 23.12.2026: budowa strony głównej i montażu wg koncepcji B; podgląd Vercel.
- 23.12.2026: projekt przeniesiony do repo mateoreklama/mateoreklama-www (gałąź main); teksty zaakceptowane przez Mateo.
