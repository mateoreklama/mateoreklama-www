<?php
// Zdjęcia naszych prac w ramkach kasetonu.
function s_pd_foto(array $d): string {
    static $n = 0; $id = 'ft-' . (++$n); $o = '';
    foreach ($d['zdjecia'] as [$foto, $alt, $podpis]) $o .= '<li><figure>' . pic($foto, $alt, '(max-width: 700px) 100vw, 33vw') . '<figcaption>' . e($podpis) . '</figcaption></figure></li>';
    return '<section class="sek ft" aria-labelledby="' . $id . '"><div class="wew"><h2 id="' . $id . '">' . e($d['h2']) . '</h2><ul>' . $o . '</ul></div></section>';
}
