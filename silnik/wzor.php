<?php
// Tryb wzoru (strona demo pod /demo/<id>/<wersja>/ na odprojektudorealizacji.pl). Włączany polem "wzor" w projekt/strona.json:
//   "wzor": {"sciezka": "/demo/fuga/rozbudowana", "hub": "/demo/fuga/" (opcjonalnie, gdy jest karta klienta), "wzory": "/wzory-stron"}
// Przerabia gotowy katalog wyjścia: prefiks adresów, CSS do assets/style.css (CSP strony jest globalne),
// tel:/mailto: zablokowane (href="#" data-demo), linki w pasku demo, bez sitemap/llms/JSON-LD/manifestu/.htaccess.
function wzor_przerob(string $out, array $w, string $style): void {
    $pre = rtrim($w['sciezka'], '/');
    $pfx = fn(string $s): string => preg_replace('~(?<![\w.:/])/(?!/)~', $pre . '/', $s);
    // CSS: adresy fontów i masek z prefiksem
    $css = preg_replace('~url\((["\']?)/~', 'url($1' . $pre . '/', $style);
    @mkdir("$out/assets", 0777, true);
    file_put_contents("$out/assets/style.css", $css);
    $v = substr(md5($css), 0, 8);
    foreach (glob("$out/*.html") as $file) {
        if (basename($file) === 'zaslepka.html') { unlink($file); continue; }
        $h = file_get_contents($file);
        $h = preg_replace('~<style>.*?</style>~s', '<link rel="stylesheet" href="/assets/style.css?v=' . $v . '">', $h, 1);
        $h = preg_replace('~\s*<script type="application/ld\+json">.*?</script>~s', '', $h);
        $h = preg_replace('~\s*<link rel="manifest"[^>]*>~', '', $h);
        // atrybuty z adresem zaczynającym się od "/" (href, src, action, content tylko dla og/twitter nie dotyczy: są absolutne https)
        $h = preg_replace_callback('~\b(href|src|action|imagesrcset|srcset)="([^"]*)"~', function ($m) use ($pre) {
            $val = $m[2];
            if ($m[1] === 'srcset' || $m[1] === 'imagesrcset') {
                $val = preg_replace('~(^|,\s*)/(?!/)~', '$1' . $pre . '/', $val);
            } elseif (str_starts_with($val, '/') && !str_starts_with($val, '//')) {
                $val = $pre . $val;
            }
            return $m[1] . '="' . $val . '"';
        }, $h);
        $h = preg_replace('~href="(tel|mailto):[^"]*"~', 'href="#" data-demo', $h);
        $h = preg_replace('~(<form[^>]*?) action="[^"]*"~', '$1 action="#" data-demo', $h);
        $h = preg_replace('~(<aside class="demo-bar"[^>]*>.*?)(</aside>)~s', '$1' . (!empty($w['hub']) ? '<a href="' . $w['hub'] . '">Wszystkie wersje</a>' : '') . '<a href="' . ($w['wzory'] ?? '/wzory-stron') . '">Wzory stron</a>$2', $h, 1);
        file_put_contents($file, $h);
    }
    foreach (['sitemap.xml', 'llms.txt', 'robots.txt', 'site.webmanifest', 'vercel.json', '.htaccess', 'kontakt.php', 'zaslepka.html'] as $f) { @unlink("$out/$f"); }
}
