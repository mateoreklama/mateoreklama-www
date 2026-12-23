<?php
// Strona realizacji: nagłówek z metryczką i zrzuty (komputer, telefon) albo zdjęcia.
function s_pd_case(array $d, array $p): string {
    $m = ''; foreach ($d['meta'] as [$k, $v]) $m .= '<div><dt>' . e($k) . '</dt><dd>' . e($v) . '</dd></div>';
    $ek = '';
    if (!empty($d['desk'])) $ek .= '<figure class="cs-d"><section class="cs-ekr" tabindex="0" aria-label="Zrzut całej strony, można przewijać">' . pic($d['desk'], 'Strona główna ' . $d['nazwa'] . ' na komputerze', '(max-width: 960px) 100vw, 56rem', '', true) . '</section><figcaption>Na komputerze (przewiń w ramce)</figcaption></figure>';
    foreach ($d['mob'] ?? [] as $i => $n) $ek .= '<figure class="cs-m"><section class="cs-ekr" tabindex="0" aria-label="Zrzut z telefonu ' . ($i + 1) . ', można przewijać">' . pic($n, $d['nazwa'] . ' na telefonie, widok ' . ($i + 1), '(max-width: 700px) 45vw, 17rem') . '</section></figure>';
    if ($ek) $ek = '<section class="sek cs-z" aria-labelledby="cs-z"><div class="wew"><h2 id="cs-z">Jak to wygląda</h2><div class="cs-g">' . $ek . '</div></div></section>';
    if (!empty($d['zdjecia'])) { $f = ''; foreach ($d['zdjecia'] as [$n, $alt]) $f .= '<figure>' . pic($n, $alt, '(max-width: 700px) 100vw, 40rem') . '</figure>'; $ek = '<section class="sek cs-z" aria-labelledby="cs-z"><div class="wew"><h2 id="cs-z">Zdjęcia z realizacji</h2><div class="cs-f">' . $f . '</div></div></section>'; }
    $o = ''; foreach ($d['opis'] as $a) $o .= '<p>' . e($a) . '</p>';
    $z = ''; foreach ($d['zakres'] as $x) $z .= '<li>' . e($x) . '</li>';
    return '<section class="pg" aria-labelledby="pg-h"><div class="wew">' . crumbs($p['breadcrumb'], $p['rodzic'] ?? null) . '<h1 id="pg-h">' . e($d['h1']) . '</h1><p class="lead">' . e($d['lead']) . '</p><dl class="cs-meta">' . $m . '</dl></div></section>'
        . '<section class="sek bl bl--bok" aria-labelledby="cs-o"><div class="wew bl-g"><h2 id="cs-o">' . e($d['h2']) . '</h2><div class="bl-t">' . $o . '</div></div></section>'
        . $ek
        . '<section class="sek bl bl--numery bl--sciana" aria-labelledby="cs-s"><div class="wew"><h2 id="cs-s">Zakres prac</h2><ul class="bl-l bl-l--n">' . $z . '</ul>' . (empty($d['adres']) ? '' : '<a class="lk" href="' . $d['adres'] . '" rel="noopener">Otwórz stronę ' . e($d['nazwa']) . ' ' . ikona('arrow-up-right') . '</a>') . '</div></section>';
}
