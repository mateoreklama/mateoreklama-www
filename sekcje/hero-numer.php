<?php
// Hero strony jednostronicowej: jedna akcja. Gigantyczny numer telefonu pod nagłówkiem, kotwice do sekcji i mały kadr w łuku.
// Dane: foto, alt, lead, kotwice[[tekst, href]], zacheta? (krótkie zdanie nad numerem)   (h1 ze strony)
function s_hero_numer(array $d, array $p): string {
    $o = '<section class="hnr ton-ciemny"><div class="container hnr__grid"><div class="hnr__txt"><h1>' . e($p['h1']) . '</h1><p class="hnr__lead">' . e($d['lead']) . '</p>'
       . (!empty($d['zacheta']) ? '<p class="hnr__z">' . e($d['zacheta']) . '</p>' : '') . tel_link('hnr__num')
       . '<ul class="hnr__kot" role="list">';
    foreach ($d['kotwice'] as [$t, $h]) { $o .= '<li><a class="strzalka" href="' . e($h) . '">' . e($t) . '</a></li>'; }
    return $o . '</ul></div><div class="hnr__foto">' . pic($d['foto'], $d['alt'], '(min-width: 900px) 420px, 60vw', '', true) . '</div></div></section>';
}
