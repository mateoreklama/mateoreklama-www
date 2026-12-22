<?php
// Wstęp: duże zdanie jako H2 (przy przewijaniu słowa zmieniają kolor, premium.js) obok wysokiego zdjęcia z paralaksą.
// Dane: id, ton, h2, akapity[], link?[tekst, href], foto, alt
function s_wstep_slowa(array $d): string {
    $id = e($d['id']);
    $o = '<section class="wst sekcja ' . e($d['ton'] ?? 'ton-jasny') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container wst__grid"><div class="wst__txt"><h2 class="wst__h2" id="' . $id . '-t">' . hn($d['h2']) . '</h2>';
    foreach ($d['akapity'] as $a) { $o .= '<p>' . e($a) . '</p>'; }
    if (!empty($d['link'])) { $o .= '<p><a class="strzalka" href="' . e($d['link'][1]) . '">' . e($d['link'][0]) . '</a></p>'; }
    return $o . '</div><div class="wst__foto r-para">' . pic($d['foto'], $d['alt'], '(min-width: 900px) 520px, 100vw') . '</div></div></section>';
}
