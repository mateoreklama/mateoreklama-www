<?php
// Generator strony: php silnik/build.php
// Czyta projekt/strona.json (treść, kierunek, układ stron z sekcji), projekt/obrazy.json (z silnik/obrazy.py),
// baza/baza.css + baza/ruch.css + kierunki/<kierunek>.css + sekcje/<typ>.css|php i zapisuje gotową stronę do src/.
declare(strict_types=1);
$ROOT = dirname(__DIR__);
$S = json_decode(file_get_contents(getenv("STRONA_JSON") ?: "$ROOT/projekt/strona.json"), true, 512, JSON_THROW_ON_ERROR);
// PROJEKT_DIR=<katalog> (np. projekt/wczep): logo, stopka, nagłówek, ikony strony i zdjęcia (img/) osobnego wzoru, bez ruszania projekt/.
$PROJ = getenv("PROJEKT_DIR") ?: "$ROOT/projekt";
$IMGDIR = getenv("PROJEKT_DIR") ? "$PROJ/img" : "$ROOT/src/assets/img";
$IMG = json_decode(file_get_contents("$PROJ/obrazy.json"), true, 512, JSON_THROW_ON_ERROR);
require "$ROOT/silnik/lib.php";

$out = getenv("WYJSCIE") ?: "$ROOT/src";   // WYJSCIE=<katalog> buduje gdzie indziej (np. wzór w repo strony)
@mkdir($out, 0777, true);
// Czyścimy src/ poza zdjęciami (generuje je silnik/obrazy.py).
$it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($out, FilesystemIterator::SKIP_DOTS), RecursiveIteratorIterator::CHILD_FIRST);
foreach ($it as $f) { $p = $f->getPathname(); if (str_starts_with($p, "$out/assets/img")) continue; $f->isDir() ? @rmdir($p) : unlink($p); }
foreach (['assets/fonts', 'assets/js', 'assets/img'] as $d) { @mkdir("$out/$d", 0777, true); }
if ("$out/assets/img" !== $IMGDIR && is_dir($IMGDIR)) { foreach (glob("$IMGDIR/*") as $im) { copy($im, "$out/assets/img/" . basename($im)); } }   // zdjęcia z obrazy.py do innego katalogu wyjścia

// Sekcje użyte na stronach
$typy = [];
foreach ($S['strony'] as $p) { foreach ($p['sekcje'] as $sk) { $typy[$sk['typ']] = true; } }
$css = file_get_contents("$ROOT/baza/baza.css") . "\n" . file_get_contents("$ROOT/baza/ruch.css") . "\n" . file_get_contents("$ROOT/baza/efekty.css") . "\n" . file_get_contents("$ROOT/kierunki/{$S['kierunek']}.css");
$css .= "\n@layer sections {\n";
foreach (array_keys($typy) as $t) {
    // Sekcje własne projektu (projekt/sekcje/, strona główna projektowana od zera, decyzja Mateo 2026-12-21) mają pierwszeństwo przed biblioteką.
    $dir = file_exists("$ROOT/projekt/sekcje/$t.php") ? "$ROOT/projekt/sekcje" : "$ROOT/sekcje";
    if (!file_exists("$dir/$t.php")) { fwrite(STDERR, "Brak sekcji: $t\n"); exit(1); }
    require_once "$dir/$t.php";
    $css .= (file_exists("$dir/$t.css") ? file_get_contents("$dir/$t.css") : '') . "\n";
}
foreach ($S['strony'] as $p) { foreach ($p['sekcje'] as $sk) {
    $fn = 's_' . str_replace('-', '_', $sk['typ']) . '_css';
    if (function_exists($fn)) { $css .= $fn($sk) . "\n"; }
} }
$css .= "}\n";
// Fonty: kopiujemy tylko te, które kierunek deklaruje
preg_match_all('~/assets/fonts/([a-z0-9-]+\.woff2)~', $css, $m);
$fonts = array_unique($m[1]);
foreach ($fonts as $fn) {
    $src = file_exists("$ROOT/projekt/fonty/$fn") ? "$ROOT/projekt/fonty/$fn" : "$ROOT/biblioteka/fonty/$fn";   // projekt/fonty = dowolny font OFL dodany przez tools/dodaj_font.sh
    if (!file_exists($src)) { fwrite(STDERR, "Brak fontu w projekt/fonty ani biblioteka/fonty: $fn (dodaj: tools/dodaj_font.sh <nazwa-fontsource>)\n"); exit(1); }
    copy($src, "$out/assets/fonts/$fn");
}
$css = minify_css($css);
$stamp = file_exists("$PROJ/stempel.txt") ? trim(file_get_contents("$PROJ/stempel.txt")) . "\n" : '';
$style = $stamp . $css;
$styleHash = sha($style);
$scriptHash = sha('document.documentElement.classList.add("js")');

copy("$ROOT/statyczne/main.js", "$out/assets/js/main.js");
$jsv = substr(md5_file("$out/assets/js/main.js"), 0, 8);
// Pakiet premium (GSAP + Lenis lokalnie): "premium": true w strona.json. premium.js jest loaderem: biblioteki ładuje dopiero po załadowaniu strony i nigdy przy prefers-reduced-motion.
$premiumTag = '';
if (!empty($S['premium'])) {
    @mkdir("$out/assets/js/vendor", 0777, true);
    foreach (glob("$ROOT/statyczne/vendor/*.js") as $vf) { copy($vf, "$out/assets/js/vendor/" . basename($vf)); }
    copy("$ROOT/statyczne/premium.js", "$out/assets/js/premium.js");
    $premiumTag = '<script src="/assets/js/premium.js?v=' . substr(md5_file("$out/assets/js/premium.js"), 0, 8) . '" defer></script>' . "\n  ";
}
foreach (['favicon.svg', 'apple-touch-icon.png'] as $f) { if (file_exists("$PROJ/$f")) copy("$PROJ/$f", "$out/$f"); }
foreach (['og.jpg', 'icon-192.png', 'icon-512.png'] as $f) { if (file_exists("$PROJ/$f")) copy("$PROJ/$f", "$out/assets/img/$f"); }
$ogv = file_exists("$out/assets/img/og.jpg") ? substr(md5_file("$out/assets/img/og.jpg"), 0, 8) : '0';
$preFonts = '';
foreach ($fonts as $fn) { if (!str_contains($fn, '-ext-')) $preFonts .= '<link rel="preload" href="/assets/fonts/' . $fn . '" as="font" type="font/woff2" crossorigin>' . "\n  "; }

$f = $S['firma']; $base = $S['url'];
foreach ($S['strony'] as $key => $p) {
    $body = '';
    $pre = $preFonts; $skrTag = '';
    foreach ($p['sekcje'] as $i => $sk) {
        $fn = 's_' . str_replace('-', '_', $sk['typ']);
        $h = $fn($sk, $p);
        if (!empty($sk['jasna'])) {
            // "dalsze": pierwsza <section> zostaje ciemna (leży pod nagłówkiem strony)
            $n = 0; $h = preg_replace_callback('/<section class="/', function ($m) use (&$n, $sk) { return ($n++ === 0 && $sk['jasna'] === 'dalsze') ? $m[0] : '<section class="jasna '; }, $h);
        }
        $body .= $h . "\n";
        // własny skrypt sekcji: projekt/sekcje/<typ>.js, ładowany tylko na stronach z tą sekcją
        $js = "$PROJ/sekcje/{$sk['typ']}.js";
        if (file_exists($js)) { copy($js, "$out/assets/js/{$sk['typ']}.js"); $skrTag .= '<script src="/assets/js/' . $sk['typ'] . '.js?v=' . substr(md5_file($js), 0, 8) . '" defer></script>' . "\n  "; }
        if ($i === 0 && !empty($sk['foto']) && in_array($sk['typ'], ['hero-foto', 'naglowek-pod', 'hero-przelacznik', 'wcz-hero', 'wcz-glowa', 'wl-hero'], true)) {
            $pre .= preload_hero($sk['foto'], ['wl-hero' => '(max-width: 960px) 165vw, 124vw', 'hero-foto' => '100vw', 'hero-przelacznik' => '(min-width: 900px) 700px, 100vw', 'wcz-hero' => '(min-width: 900px) 40vw, 100vw', 'wcz-glowa' => '(min-width: 900px) 52vw, 100vw'][$sk['typ']] ?? '(min-width: 900px) 760px, 100vw') . "\n  ";
        }
    }
    $url = $base . ($p['slug'] === '/' ? '/' : $p['slug']);
    $robots = !empty($S['noindex']) || in_array($key, ['blad404', 'dziekujemy'], true) ? '<meta name="robots" content="noindex, nofollow">' : '<meta name="robots" content="index, follow">';
    $html = '<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>' . e($p['title']) . '</title>
  <meta name="description" content="' . e($p['description']) . '">
  <link rel="canonical" href="' . $url . '">
  ' . $robots . '
  <meta name="theme-color" content="' . $S['theme_color'] . '">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="pl_PL">
  <meta property="og:site_name" content="' . e($f['nazwa']) . '">
  <meta property="og:title" content="' . e($p['og_title'] ?? $p['title']) . '">
  <meta property="og:description" content="' . e($p['og_description'] ?? $p['description']) . '">
  <meta property="og:url" content="' . $url . '">
  <meta property="og:image" content="' . $base . '/assets/img/og.jpg?v=' . $ogv . '">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="' . e($f['nazwa'] . ', ' . $f['opis_krotki']) . '">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  ' . $pre . '<style>' . $style . '</style>
  <script>document.documentElement.classList.add("js")</script>
  <script src="/assets/js/main.js?v=' . $jsv . '" defer></script>
  ' . $premiumTag . $skrTag . '<script type="application/ld+json">
' . ld_graph($key, $p) . '
  </script>
</head>
<body>
  ' . header_html($p['slug']) . '
  <main id="tresc">
' . $body . '  </main>
  ' . footer_html() . '
</body>
</html>
';
    // Podstrony jeszcze niezbudowane prowadzą na działającą stronę (te same adresy), żeby podgląd nie miał 404.
    foreach ($S['niezbudowane'] ?? [] as $n) { $html = preg_replace('~href="(' . $n . '[^"]*)"~', 'href="https://mateoreklama.pl$1"', $html); }
    @mkdir(dirname("$out/{$p['plik']}"), 0777, true);
    file_put_contents("$out/{$p['plik']}", nbsp_html($html));
}

// Zaślepka (503 w trybie podglądu na VPS): ten sam CSS, więc ten sam hash w CSP
file_put_contents("$out/zaslepka.html", nbsp_html('<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Strona w przygotowaniu | ' . e($f['nazwa']) . '</title>
  <meta name="description" content="Nowa strona ' . e($f['nazwa'] . ', ' . $f['opis_krotki']) . ' jest w przygotowaniu. Zadzwoń, żeby umówić wizytę.">
  <meta name="robots" content="noindex, nofollow">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <style>' . $style . '</style>
</head>
<body>
  <main id="tresc"><section class="sekcja ton-ciemny"><div class="container prose"><h1>Nowa strona ' . e($f['nazwa']) . ' jest w przygotowaniu</h1><p>Zadzwoń: ' . tel_link() . ' lub napisz: <a href="mailto:' . $f['email'] . '">' . e($f['email']) . '</a>.</p></div></section></main>
</body>
</html>
'));

// sitemap, robots, llms, manifest
$mapa = array_filter($S['strony'], fn($p, $k) => !in_array($k, ['blad404', 'dziekujemy'], true), ARRAY_FILTER_USE_BOTH);
$sm = '<?xml version="1.0" encoding="UTF-8"?>' . "\n" . '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' . "\n";
foreach ($mapa as $p) { $sm .= '  <url><loc>' . $base . ($p['slug'] === '/' ? '/' : $p['slug']) . "</loc></url>\n"; }
file_put_contents("$out/sitemap.xml", $sm . "</urlset>\n");
file_put_contents("$out/robots.txt", !empty($S['noindex']) ? "# DEMO: blokada indeksowania wersji podglądowej.\nUser-agent: *\nDisallow: /\n" : "User-agent: *\nAllow: /\nSitemap: $base/sitemap.xml\n");
$ll = "# {$f['nazwa']}\n\n> {$f['opis_llms']}\n\n## Strony\n";
foreach ($mapa as $p) { $ll .= '- [' . $p['breadcrumb'] . '](' . $base . ($p['slug'] === '/' ? '/' : $p['slug']) . ")\n"; }
file_put_contents("$out/llms.txt", $ll);
file_put_contents("$out/site.webmanifest", json_encode(['name' => $f['nazwa'], 'short_name' => $f['nazwa'], 'start_url' => '/', 'display' => 'browser', 'background_color' => $S['theme_color'], 'theme_color' => $S['theme_color'], 'icons' => [['src' => '/assets/img/icon-192.png', 'sizes' => '192x192', 'type' => 'image/png'], ['src' => '/assets/img/icon-512.png', 'sizes' => '512x512', 'type' => 'image/png']]], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PRETTY_PRINT));
foreach (['kontakt.php'] as $s) { if (file_exists("$ROOT/statyczne/$s")) copy("$ROOT/statyczne/$s", "$out/$s"); }
// Antyspam i PHPMailer (config.php z hasłem SMTP powstaje tylko na serwerze, nigdy w repo).
if (is_dir("$ROOT/statyczne/_form")) { @mkdir("$out/_form/phpmailer", 0777, true); foreach (glob("$ROOT/statyczne/_form/phpmailer/*.php") as $pf) copy($pf, "$out/_form/phpmailer/" . basename($pf)); }
file_put_contents("$out/.vercelignore", "kontakt.php\n_form\n");
$ht = file_get_contents("$ROOT/statyczne/.htaccess");
$ht = preg_replace("~script-src 'self'[^;]*; style-src [^;]*;~", "script-src 'self' '$scriptHash'; style-src 'self' '$styleHash';", $ht);
file_put_contents("$out/.htaccess", $ht);
// Podgląd na Vercel tylko przez link ?podglad=TOKEN (w repo jest sam skrót SHA-256 tokenu).
$skrot = trim(file_get_contents(__DIR__ . '/../projekt/podglad.sha256'));
file_put_contents("$out/middleware.js", str_replace('__SKROT__', $skrot, <<<'JS'
const SKROT = '__SKROT__';
const skrot = async (t) => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))].map((b) => b.toString(16).padStart(2, '0')).join('');

export default async function middleware(req) {
  const url = new URL(req.url);
  const q = url.searchParams.get('podglad');
  if (q && (await skrot(q)) === SKROT) {
    url.searchParams.delete('podglad');
    return new Response(null, { status: 302, headers: {
      Location: url.pathname.replace(/^\/+/, '/') + url.search,
      'Set-Cookie': `podglad=${q}; Path=/; Max-Age=2592000; Secure; HttpOnly; SameSite=Lax`,
      'Cache-Control': 'no-store',
    } });
  }
  const c = (req.headers.get('cookie') || '').match(/(?:^|;\s*)podglad=([\w-]+)/);
  if (c && (await skrot(c[1])) === SKROT) return;
  return new Response('<!doctype html><html lang="pl"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Podgląd zamknięty</title><p>Ta strona jest w przygotowaniu.</p></html>', {
    status: 403,
    headers: { 'Content-Type': 'text/html; charset=utf-8', 'X-Robots-Tag': 'noindex, nofollow', 'Cache-Control': 'no-store' },
  });
}

JS));
// Podgląd na Vercel (bez .htaccess): te same nagłówki w vercel.json obok src/
$csp = "default-src 'self'; script-src 'self' '$scriptHash'; style-src 'self' '$styleHash'; img-src 'self' data:; font-src 'self'; form-action 'self'; frame-ancestors 'none'; base-uri 'self'; object-src 'none'";
file_put_contents("$out/vercel.json", json_encode(['cleanUrls' => true, 'trailingSlash' => true, 'redirects' => [['source' => '/wycena', 'destination' => '/wycena-strony-internetowej/', 'permanent' => true], ['source' => '/wycena/', 'destination' => '/wycena-strony-internetowej/', 'permanent' => true]], 'headers' => [['source' => '/(.*)', 'headers' => array_merge([['key' => 'Content-Security-Policy', 'value' => $csp], ['key' => 'X-Content-Type-Options', 'value' => 'nosniff'], ['key' => 'Referrer-Policy', 'value' => 'strict-origin-when-cross-origin']], !empty($S['noindex']) ? [['key' => 'X-Robots-Tag', 'value' => 'noindex, nofollow']] : [])]]], JSON_UNESCAPED_SLASHES | JSON_PRETTY_PRINT));
if (!empty($S['wzor'])) { require "$ROOT/silnik/wzor.php"; wzor_przerob($out, $S['wzor'], $style); }
echo 'OK: ' . count($S['strony']) . ' stron, sekcje: ' . implode(', ', array_keys($typy)) . ', CSS ' . strlen($css) . " B\n";
