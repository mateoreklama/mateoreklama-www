<?php
// Strona projektu w kolorach klienta (24.12.2026). Barwy: klasa .kl-<nazwa> w @layer tokens kierunku.
function s_pd_projekt(array $d, array $p): string {
    $k = 'pj kl-' . $d['kolor'];
    $m = ''; foreach ($d['meta'] as [$a, $b]) $m .= '<div><dt>' . e($a) . '</dt><dd>' . e($b) . '</dd></div>';
    $o = '<section class="' . $k . ' pj-h" aria-labelledby="pj-h"><div class="pj-t">' . crumbs($p['breadcrumb'], $p['rodzic'] ?? null) . '<div class="pj-g"><h1 id="pj-h">' . e($d['h1']) . '</h1><p class="lead">' . e($d['lead']) . '</p></div></div><div class="pj-e pj-e--' . ($d['hero_uklad'] ?? 'ekran') . '">' . pic($d['foto'], $d['foto_alt'], '100vw', '', true) . '</div><dl class="pj-m">' . $m . '</dl></section>';
    $o .= '<section class="' . $k . ' pj-o" aria-labelledby="pj-o"><h2 id="pj-o">' . e($d['h2']) . '</h2><p>' . e($d['opis']) . '</p></section>';
    foreach ($d['sceny'] as $i => $s) {
        $f = ''; foreach ($s['foto'] as [$n, $alt]) $f .= '<div>' . pic($n, $alt, ($s['uklad'] === 'telefony') ? '(max-width: 700px) 45vw, 20rem' : '(max-width: 700px) 100vw, 58vw') . '</div>';
        $o .= '<section class="' . $k . ' pj-s pj-s--' . $s['uklad'] . (empty($s['tlo']) ? '' : ' pj-s--' . $s['tlo']) . '" aria-labelledby="pj-s' . $i . '"><div class="pj-x"><h2 id="pj-s' . $i . '">' . e($s['h2']) . '</h2><p>' . e($s['tekst']) . '</p></div><div class="pj-f">' . $f . '</div></section>';
    }
    $z = ''; foreach ($d['zakres'] as $x) $z .= '<li>' . e($x) . '</li>';
    $o .= '<section class="' . $k . ' pj-z" aria-labelledby="pj-z"><h2 id="pj-z">Zakres prac</h2><div><ul>' . $z . '</ul>' . (empty($d['adres']) ? '' : '<a class="lk" href="' . $d['adres'] . '" rel="noopener">Otwórz ' . e($d['adres_nazwa']) . ' ' . ikona('arrow-up-right') . '</a>') . '</div></section>';
    $n = $d['nastepny'];
    return $o . '<section class="pj kl-' . $n['kolor'] . ' pj-n" aria-labelledby="pj-n"><a href="' . $n['link'] . '"><span>Następny projekt</span><h2 id="pj-n">' . e($n['nazwa']) . '</h2><span class="pj-i">' . pic($n['foto'], '', '92vw') . '</span></a></section>';
}
