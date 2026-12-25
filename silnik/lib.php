<?php
// Funkcje wspólne generatora (bez bibliotek). Dane: global $S (projekt/strona.json), $IMG (projekt/obrazy.json).
declare(strict_types=1);

function e(string $s): string { $s = preg_replace('/(?<=^|\s)([aiouwzAIOUWZ])\s+/u', "\$1\u{00A0}", $s); return htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8'); }
// Twarda spacja po jednoliterowych spójnikach (i, a, o, u, w, z) w tekście całej strony.
// Pomija <script>, <style>, <svg>, <template>, <textarea>, <pre>, <code>, komentarze i atrybuty.
function nbsp_html(string $html): string {
    $blok = [];
    $html = preg_replace_callback('~<(script|style|svg|template|textarea|pre|code)\b.*?</\1>|<!--.*?-->~is', function ($m) use (&$blok) {
        $blok[] = $m[0]; return "\x01" . (count($blok) - 1) . "\x01";
    }, $html);
    $html = preg_replace_callback('~>([^<]+)<~u', function ($m) {
        return '>' . preg_replace('~(?<![\p{L}\p{N}\-/&;])([aiouwzAIOUWZ]) +(?=[^\s<])~u', "$1\u{00A0}", $m[1]) . '<';
    }, $html);
    return preg_replace_callback('~\x01(\d+)\x01~', fn($m) => $blok[(int)$m[1]], $html);
}
// Ikony Phosphor (MIT, biblioteka/ikony/, 6 stylów: thin, light, regular, bold, fill, duotone).
// Styl strony z projekt/strona.json → "ikony": {"styl": "duotone"}; nazwy: https://phosphoricons.com (np. scissors, phone, map-pin).
function ikona(string $nazwa, string $cls = 'ik', ?string $styl = null): string {
    global $S; static $zb = [];
    $styl = $styl ?? ($S['ikony']['styl'] ?? 'regular');
    if (!isset($zb[$styl])) $zb[$styl] = json_decode(gzdecode(file_get_contents(dirname(__DIR__) . "/biblioteka/ikony/phosphor-$styl.json.gz")), true, 4, JSON_THROW_ON_ERROR);
    if (!isset($zb[$styl][$nazwa])) throw new RuntimeException("Brak ikony Phosphor „{$nazwa}” w stylu $styl");
    return '<svg class="' . $cls . '" viewBox="0 0 256 256" fill="currentColor" aria-hidden="true" focusable="false">' . $zb[$styl][$nazwa] . '</svg>';
}
// Jasny (j) czy ciemny (c) tekst na kolorze klienta.
function fol_tusz(string $hex): string {
    $l = 0; foreach ([[1, .2126], [3, .7152], [5, .0722]] as [$o, $w]) { $c = hexdec(substr($hex, $o, 2)) / 255; $l += $w * ($c <= .03928 ? $c / 12.92 : (($c + .055) / 1.055) ** 2.4); }
    return ($l + .05) / .055 > 1.03 / ($l + .05) ? 'c' : 'j';
}
function ik(?string $nazwa, string $cls = 'ik'): string { return $nazwa ? ikona($nazwa, $cls) : ''; }
function nowrap(string $s): string { return '<span class="nowrap">' . str_replace(' ', "\u{00A0}", e($s)) . '</span>'; }
function cena(int|string $n): string { return is_int($n) ? 'od ' . $n . ' zł' : e($n); }
function nn(int $i): string { return str_pad((string)($i + 1), 2, '0', STR_PAD_LEFT); }
function sha(string $s): string { return 'sha256-' . base64_encode(hash('sha256', $s, true)); }
function tel_link(string $cls = 'tel'): string { global $S; return '<a class="' . $cls . '" href="tel:' . $S['firma']['telefon_tel'] . '">' . nowrap($S['firma']['telefon']) . '</a>'; }
function slowa(string $t): string { $o = ''; foreach (explode(' ', $t) as $w) { $o .= '<span>' . e($w) . '</span> '; } return rtrim($o); }
function h(string $tag, string $txt, string $id = '', string $cls = ''): string {
    return '<' . $tag . ($id ? ' id="' . $id . '"' : '') . ($cls ? ' class="' . $cls . '"' : '') . '>' . e($txt) . '</' . $tag . '>';
}
function akcje(array $btns): string {
    $o = '<p class="akcje">';
    foreach ($btns as $i => [$txt, $href]) { $o .= '<a class="btn' . ($i ? ' btn--obrys' : '') . '" href="' . e($href) . '">' . (str_starts_with($href, 'tel:') ? nowrap($txt) : e($txt)) . '</a> '; }
    return rtrim($o) . '</p>';
}

/** <picture> WebP z width/height (od 2026-12-21 bez AVIF: decyzja Mateo). $sizes jak w HTML. */
function pic(string $name, string $alt, string $sizes, string $cls = '', bool $eager = false): string {
    global $IMG;
    if (!isset($IMG[$name])) { fwrite(STDERR, "Brak zdjęcia: $name\n"); exit(1); }
    $m = $IMG[$name];
    $set = function (string $ext) use ($name, $m): string { return implode(', ', array_map(fn($w) => "/assets/img/$name-$w.$ext {$w}w", $m['ws'])); };
    $mid = in_array(800, $m['ws'], true) ? 800 : $m['ws'][0];
    $attr = $eager ? ' fetchpriority="high" decoding="async"' : ' loading="lazy" decoding="async"';
    return '<picture><source type="image/webp" srcset="' . $set('webp') . '" sizes="' . e($sizes) . '">'
        . '<img' . ($cls ? ' class="' . e($cls) . '"' : '') . ' src="/assets/img/' . $name . '-' . $mid . '.webp" alt="' . e($alt) . '" width="' . $m['w'] . '" height="' . $m['h'] . '"' . $attr . '></picture>';
}
function preload_hero(string $name, string $sizes): string {
    global $IMG; $m = $IMG[$name];
    return '<link rel="preload" as="image" type="image/webp" href="/assets/img/' . $name . '-' . max($m['ws']) . '.webp" imagesrcset="' . implode(', ', array_map(fn($w) => "/assets/img/$name-$w.webp {$w}w", $m['ws'])) . '" imagesizes="' . e($sizes) . '" fetchpriority="high">';
}
/** Nagłówek z chwytami (hn(), 2026-12-21, efekty.css): *słowo* = drugi krój (--f-akcent, np. szeryfowa kursywa), _słowo_ = ręcznie rysowane podkreślenie,
 *  [[foto:nazwa]] = małe zdjęcie w zdaniu (dekoracja, aria-hidden). W danych sekcji używasz tylko tych znaczników, bez HTML. */
function hn(string $s): string {
    global $IMG;
    $o = e($s);
    $o = preg_replace('/\*([^*]+)\*/u', '<em class="h-akc">$1</em>', $o);
    $o = preg_replace('/(?<![\p{L}\d])_([^_]+)_(?![\p{L}\d])/u', '<span class="h-podkr">$1</span>', $o);
    return preg_replace_callback('/\[\[foto:([a-z0-9-]+)\]\]/', function ($m) use ($IMG) {
        if (!isset($IMG[$m[1]])) { fwrite(STDERR, "Brak zdjęcia w nagłówku: {$m[1]}\n"); exit(1); }
        $i = $IMG[$m[1]]; $w = $i['ws'][0];
        return '<span class="h-foto" aria-hidden="true"><img src="/assets/img/' . $m[1] . '-' . $w . '.webp" alt="" width="' . $w . '" height="' . round($i['h'] * $w / $i['w']) . '" loading="lazy" decoding="async"></span>';
    }, $o);
}
/** Tekst nagłówka bez znaczników hn() (do title, alt, JSON-LD). */
function h_plain(string $s): string { return trim(preg_replace(['/\[\[foto:[a-z0-9-]+\]\]\s*/', '/[*_]([^*_]+)[*_]/u'], ['', '$1'], $s)); }

function minify_css(string $css): string {
    $css = preg_replace('~/\*.*?\*/~s', '', $css);
    $css = preg_replace('~\s+~', ' ', $css);
    $css = preg_replace('~\s*([{};,>])\s*~', '$1', $css);
    $css = preg_replace('~:\s+~', ':', $css);
    return trim(str_replace(';}', '}', $css));
}

function crumbs(string $name, ?array $rodzic = null): string {
    $r = $rodzic ? '<li><a href="' . $rodzic[1] . '">' . e($rodzic[0]) . '</a></li>' : '';
    return '<nav class="crumbs" aria-label="Okruszki"><ol><li><a href="/">Strona główna</a></li>' . $r . '<li aria-current="page">' . e($name) . '</li></ol></nav>';
}

function header_html(string $cur): string {
    global $S, $ROOT, $PROJ;
    // Nagłówek projektu (naglowek.php z funkcją naglowek_projektu()), gdy układ startera nie pasuje.
    if (is_file("$PROJ/naglowek.php")) { require_once "$PROJ/naglowek.php"; return naglowek_projektu($cur, trim(file_get_contents("$PROJ/logo.svg"))); }
    $f = $S['firma'];
    $items = '';
    foreach ($S['menu'] as [$name, $href]) { $items .= '<li><a href="' . $href . '"' . ($href === $cur ? ' aria-current="page"' : '') . '>' . e($name) . '</a></li>'; }
    $dd = '';
    // Rozwijane „Usługi”: nazwa jest linkiem do przeglądu (/oferta), strzałka obok otwiera listę usług.
    if (($S['lista_uslug'] ?? true) && !empty($S['uslugi']) && !empty($S['uslugi'][0]['slug'])) {
        $list = '<ul id="nav-uslugi">';
        foreach ($S['uslugi'] as $u) { $list .= '<li><a href="' . $u['slug'] . '"' . ($u['slug'] === $cur ? ' aria-current="page"' : '') . '>' . e($u['nazwa']) . '</a></li>'; }
        $list .= '</ul>';
        $combined = false;
        foreach ($S['menu'] as [$name, $href]) {
            if ($href !== '/oferta') continue;
            $a = '<a href="/oferta"' . ($cur === '/oferta' ? ' aria-current="page"' : '') . '>' . e($name) . '</a>';
            $dd = '<li class="nav__dd">' . $a . '<button class="nav__dd-btn nav__dd-btn--strzalka" type="button" aria-expanded="false" aria-controls="nav-uslugi" aria-label="Pokaż listę usług"></button>' . $list . '</li>';
            $items = str_replace('<li>' . $a . '</li>', $dd, $items, $n);
            $combined = $n > 0;
        }
        if (!$combined) { $items = '<li class="nav__dd"><button class="nav__dd-btn" type="button" aria-expanded="false" aria-controls="nav-uslugi">Usługi</button>' . $list . '</li>' . $items; }
    }
    $demo = !empty($S['demo']) ? '<aside class="demo-bar" aria-label="Informacja o stronie">' . e($S['demo']) . '</aside>' : '';
    $logo = trim(file_get_contents("$PROJ/logo.svg"));
    return '<a class="skip-link" href="#tresc">Przejdź do treści</a>' . $demo
      . '<header class="site-header"><div class="container site-header__inner">'
      . '<a class="logo" href="/" aria-label="' . e($f['nazwa']) . ', strona główna">' . $logo . '<span>' . e($f['nazwa']) . '</span></a>'
      . '<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav" aria-label="Otwórz menu"><span class="nav-toggle__bars" aria-hidden="true"></span></button>'
      . '<nav class="nav" id="nav" aria-label="Menu główne"><ul class="nav__list">' . $items
      . '<li><a class="btn btn--sm" href="' . $S['cta'][1] . '">' . e($S['cta'][0]) . '</a></li></ul></nav></div></header>';
}

function footer_html(): string {
    global $S, $ROOT, $PROJ;
    $f = $S['firma'];
    $links = '';
    foreach (array_merge($S['menu'], [['Polityka prywatności', '/polityka-prywatnosci']]) as [$n, $h]) { $links .= '<li><a href="' . $h . '">' . e($n) . '</a></li>'; }
    $ulinks = '';
    foreach (($S['lista_uslug'] ?? true) ? $S['uslugi'] : [] as $u) { if (empty($u['slug'])) continue; $ulinks .= '<li><a href="' . $u['slug'] . '">' . e($u['nazwa']) . '</a></li>'; }
    $logo = trim(file_get_contents("$PROJ/logo.svg"));
    // Stopka projektu: każda strona ma własną (projekt/stopka.php z funkcją stopka_projektu()); poniżej tylko awaryjny układ startera.
    if (is_file("$PROJ/stopka.php")) { require_once "$PROJ/stopka.php"; return stopka_projektu($f, $logo); }
    return '<footer class="site-footer ton-ciemny"><div class="container footer__grid">'
      . '<div class="footer__brand"><a class="logo" href="/" aria-label="' . e($f['nazwa']) . ', strona główna">' . $logo . '<span>' . e($f['nazwa']) . '</span></a><p>' . e($f['opis_stopka']) . '</p></div>'
      . '<nav aria-label="Menu w stopce"><ul class="footer__list">' . $links . '</ul></nav>'
      . ($ulinks ? '<nav aria-label="Usługi w stopce"><ul class="footer__list">' . $ulinks . '</ul></nav>' : '')
      . '<div class="footer__contact"><p>' . tel_link() . '</p><p><a class="mail" href="mailto:' . $f['email'] . '">' . e($f['email']) . '</a></p><p>' . e($f['adres_krotki']) . '</p></div>'
      . '<p class="footer__legal">' . e($f['stopka_prawna']) . '</p></div></footer>';
}

function ld_graph(string $key, array $p): string {
    global $S;
    $f = $S['firma']; $base = $S['url'];
    $url = $base . ($p['slug'] === '/' ? '/' : $p['slug']);
    $biz = ['@type' => $f['schema_typ'], '@id' => "$base/#firma", 'name' => $f['nazwa'], 'url' => "$base/", 'telephone' => $f['telefon_tel'], 'email' => $f['email'], 'image' => "$base/assets/img/og.jpg",
        'address' => ['@type' => 'PostalAddress', 'streetAddress' => $f['ulica'], 'postalCode' => $f['kod'], 'addressLocality' => $f['miasto'], 'addressCountry' => 'PL'], 'areaServed' => $f['obszar'], 'vatID' => $f['vat'], 'foundingDate' => '2009', 'sameAs' => $f['same_as']];
    $g = [$biz];
    $g[] = ['@type' => $key === 'kontakt' ? 'ContactPage' : ($key === 'o-firmie' ? 'AboutPage' : 'WebPage'), '@id' => "$url#strona", 'url' => $url, 'name' => $p['title'], 'inLanguage' => 'pl-PL', 'isPartOf' => ['@id' => "$base/#witryna"], 'about' => ['@id' => "$base/#firma"]];
    if ($key === 'index') { $g[] = ['@type' => 'WebSite', '@id' => "$base/#witryna", 'url' => "$base/", 'name' => $f['nazwa'], 'inLanguage' => 'pl-PL']; }
    $cr = [['@type' => 'ListItem', 'position' => 1, 'name' => 'Strona główna', 'item' => "$base/"]];
    if (!empty($p['rodzic'])) { $cr[] = ['@type' => 'ListItem', 'position' => 2, 'name' => $p['rodzic'][0], 'item' => $base . $p['rodzic'][1]]; }
    if ($key !== 'index') { $cr[] = ['@type' => 'ListItem', 'position' => count($cr) + 1, 'name' => $p['breadcrumb'], 'item' => $url]; }
    $g[] = ['@type' => 'BreadcrumbList', 'itemListElement' => $cr];
    if (!empty($p['faq'])) {
        $g[] = ['@type' => 'FAQPage', 'mainEntity' => array_map(fn($q) => ['@type' => 'Question', 'name' => $q[0], 'acceptedAnswer' => ['@type' => 'Answer', 'text' => $q[1]]], $p['faq_lista'] ?? $S['faq'])];
    }
    foreach ($p['uslugi_schema'] ?? [] as $i => $n) {
        $g[] = ['@type' => 'Service', '@id' => "$url#usluga-$i", 'name' => $n, 'url' => $url, 'provider' => ['@id' => "$base/#firma"], 'areaServed' => $f['obszar']];
    }
    if (!empty($p['uslugi_ld'])) {
        $items = []; $i = 1;
        foreach ($S['uslugi'] as $u) {
            // Dwa formaty usług: grupy z pozycjami (cennik, bez podstron) albo usługi z własnymi podstronami (slug).
            if (isset($u['pozycje'])) { foreach ($u['pozycje'] as $poz) { $items[] = ['@type' => 'ListItem', 'position' => $i++, 'item' => ['@type' => 'Service', 'name' => $poz[0], 'description' => $poz[1], 'serviceType' => $u['nazwa'], 'provider' => ['@id' => "$base/#firma"], 'areaServed' => $f['miasto']]]; } continue; }
            $items[] = ['@type' => 'ListItem', 'position' => $i++, 'item' => ['@type' => 'Service', 'name' => $u['nazwa'], 'description' => $u['krotko'], 'url' => $base . $u['slug'], 'provider' => ['@id' => "$base/#firma"], 'areaServed' => $f['miasto']]];
        }
        $g[] = ['@type' => 'ItemList', 'name' => $p['h1'], 'itemListElement' => $items];
    }
    if (!empty($p['usluga_id'])) {
        foreach ($S['uslugi'] as $u) { if ($u['id'] === $p['usluga_id']) {
            $g[] = ['@type' => 'Service', '@id' => "$url#usluga", 'name' => $u['h1'], 'serviceType' => $u['nazwa'], 'description' => $p['description'], 'url' => $url, 'provider' => ['@id' => "$base/#firma"], 'areaServed' => ['@type' => 'City', 'name' => $f['miasto']]];
        } }
    }
    return json_encode(['@context' => 'https://schema.org', '@graph' => $g], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PRETTY_PRINT);
}

function bento_usluga(string $id): array {
    global $S;
    foreach ($S['uslugi'] as $u) { if ($u['id'] === $id) return $u; }
    fwrite(STDERR, "Brak usługi: $id\n"); exit(1);
}
