# CLAUDE.md: zasady pracy nad stroną statyczną (MATEOREKLAMA)

Czytaj na początku każdej sesji, razem z `PROJEKT.md`.

## Kolejność pracy
1. Przeczytaj `PROJEKT.md` (dane klienta, decyzje, dziennik zmian).
2. **Przeczytaj `WYGLAD.md`** (standard wyglądu: linki, typografia, rytm, kompozycja, zdjęcia, ruch).
3. **Nowa strona: najpierw kierunek wizualny**: `inspiracje-www` (8–12 stron z branży z ostatnich 60 dni, zapis w `projekt/strona.json` → `inspiracje`), kierunek z `kierunki/` (albo nowy plik obok), układ strony głównej z min. 4 różnych sekcji z `sekcje/` (albo nowa sekcja: `sekcje/<id>.php` + `.css`), podpis strony (`podpis`). Przed kodem plansza 2–3 koncepcji hero do wyboru przez Mateo (skill `mateo-static-www`, etap koncepcji). Starter to silnik i biblioteka, nie wzór wyglądu. Ruch: stała baza w `baza/ruch.css`, reszta w kierunku.
4. **Zmiany robisz w `projekt/` (treść, układ stron, zdjęcia), `kierunki/`, `sekcje/` i `baza/`. Nigdy ręcznie w `src/`** (generator go nadpisuje). Budowa: `python3 silnik/obrazy.py` (gdy doszły zdjęcia) → `python3 silnik/maski.py` (gdy są maski w `projekt/maski/`) → `python3 silnik/og.py` (gdy zmienił się hero lub kierunek) → `php silnik/build.php`.
5. Uruchom kontrolę: `python3 tools/check_site.py src` + `npx html-validate src/*.html` + `python3 tools/axe_and_shots.py src shots <axe.min.js>`.
   Dodatkowo `python3 tools/podobienstwo.py src/index.html`, sloplint Hallmark (`--render`) i krytyka Impeccable zrzutu strony głównej (powyżej 50% wspólnych klas z odciskiem lub domyślne fonty startera = zmień układ). Zero błędów = można publikować podgląd.
6. Dopisz linijkę do dziennika zmian w `PROJEKT.md` (data, co, dlaczego).
7. Wdrożenie: GitHub Actions `publikuj-vps.yml` (FTPS na cyberfolks), tryb `zaslepka` (publicznie „w przygotowaniu”, pełna strona po `?podglad=TOKEN`). **Tryb `publikacja` tylko po wyraźnym „publikuj” od Mateo.**
8. Mateo dostaje klikalny link do podglądu z tokenem. Zrzuty PNG tylko przy zmianach układu, nie po wdrożeniu poprawek.
9. Cache: generator dopisuje `?v=hash` do JS i OG; CSS jest wbudowany (hash w CSP liczy generator).

## Czego nie robić
- Nie kopiować układu sekcji startera ani odprojektudorealizacji.pl do nowego projektu; nie robić kilku wariantów różniących się tylko kolorem i fontem (warianty mają osobne układy).
- Nie używać domyślnej pary Fraunces + Manrope ani kremowego tła z szeryfowym nagłówkiem jako odruchu; ta estetyka jest OK tylko wtedy, gdy wynika z briefu branży (wpis w `PROJEKT.md`). Fonty: `biblioteka/fonty/` (7 grotesków, skrót) albo dowolny font OFL przez `bash tools/dodaj_font.sh <nazwa>` do `projekt/fonty/` (szeryf, mono, display; wąskie tylko w dużych nagłówkach branż technicznych, `WYGLAD.md` sekcja 2); pula grotesków nie jest limitem.
- Nie powtarzać „kafelków z ikonami” więcej niż raz na stronie.
- Nie dodawać frameworków, bibliotek JS, jQuery, Bootstrapa, Tailwinda z CDN, npm w `src/`.
- Nie ładować niczego z obcych domen (Google Fonts, CDN-y, ikony z zewnątrz). Fonty tylko lokalnie w woff2.
- Nie dodawać Google Maps, YouTube, GA4, Pixela bez decyzji Mateo. Każde z nich = cookies = baner zgody (patrz niżej).
- Nie wstawiać zmyślonych opinii, liczb ani certyfikatów. Brak danych = pytanie do Mateo albo `[DO UZUPEŁNIENIA]`.
- Nie używać `style=""` ani skryptów inline (CSP je blokuje). Jedyny wyjątek: skrypt `classList.add("js")`. CSS jest wbudowany w `<style>`, jego hash w CSP (`.htaccess`, `vercel.json`) wstawia generator.
- Nie podkreślać linków poza linkami w akapicie (WYGLAD.md, sekcja 1).
- Nie zmieniać kolorów poza `@layer tokens` w `kierunki/<nazwa>.css`. Sekcje używają zmiennych tonu (`--tlo`, `--tekst`, `--akcent`...), nie kolorów.

## Standardy
- HTML5 semantyczny, `lang="pl"`, jeden `h1`, hierarchia nagłówków bez przeskoków, unikalne title (30–65 zn.) i description (70–160 zn.).
- WCAG 2.2 AA: kontrast 4,5:1 tekst / 3:1 elementy, obsługa klawiatury, `:focus-visible`, skip link, etykiety pól, `alt`, cele dotykowe min. 24 px, `prefers-reduced-motion`.
- Core Web Vitals: LCP < 2,5 s, INP < 200 ms, CLS < 0,1. Obrazki AVIF/WebP + `srcset`, `width`/`height`, `loading="lazy"` poza pierwszym ekranem, `fetchpriority="high"` dla hero.
- Każda sekcja mieści się w ekranie laptopa (ok. 1440×900); za długie sekcje dzielimy.
- SEO: JSON-LD (LocalBusiness lub podtyp, FAQPage przy FAQ), canonical, OG 1200×630, sitemap.xml, robots.txt, llms.txt. Teksty przez skill `seo-mateo`.
- Teksty po polsku, naturalnie, bez korporacyjnego żargonu i nadmiaru myślników.
- Menu i stopka identyczne na każdej podstronie (pilnuje `check_site.py`). Zmieniasz menu = zmieniasz we wszystkich plikach.

## Cookies
- Domyślnie strona bez cookies i bez banera. Polityka prywatności zawsze.
- Mapa: statyczny obrazek + link do Map Google. YouTube: miniatura + `youtube-nocookie.com` po kliknięciu.
- GA4 / Pixel / Ads tylko na decyzję Mateo, wtedy baner **vanilla-cookieconsent v3** (pliki lokalnie w `assets/vendor/`), Consent Mode v2, przyciski Akceptuj/Odrzuć równorzędne, link „Ustawienia cookies” w stopce, aktualizacja CSP i polityki prywatności.

## Podgląd i produkcja
- Bez Netlify. Wszystko idzie na VPS cyberfolks: workflow `publikuj-vps.yml` (ręcznie, `workflow_dispatch`), sekrety FTP_HOST, FTP_USER, FTP_PASSWORD, PODGLAD_TOKEN.
- FTPS jawny port 21, bez SFTP. Blokada obcych IP w DirectAdmin musi być wyłączona (runnery GitHub mają zmienne IP); konto FTP ograniczone do public_html, silne hasło.
- Nagłówki, CSP i przekierowania: `src/.htaccess`. Zaślepka (503 + `zaslepka.html`) wstawiana przez `tools/build_prod.sh TOKEN` w miejsce `[ZASLEPKA-MARKER]`.
- lftp: źródło ze slashem na końcu, cel bez (`mirror -R src/ .`), inaczej pliki wylądują w podkatalogu `src/`.
- Po wdrożeniu workflow sprawdza na żywo sha256 `index.html`.
- Przed publikacją: usuń `noindex`, pasek demo, zmień `robots.txt`, domenę w canonical/OG/sitemap/JSON-LD/llms.txt, uzupełnij `zaslepka.html`.
- Hashe CSP liczy generator; `check_site.py` sprawdza ich zgodność.
- Podgląd bez VPS: projekt Vercel z katalogiem głównym `src` (generator zapisuje `src/vercel.json` z nagłówkami i cleanUrls).
