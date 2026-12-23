<?php
// Nagłówek podstrony. Warianty: tekst (domyślny), foto (kaseton ze zdjęciem), ekran (zrzut strony w ramce), boks (panel z faktami).
function s_pd_glowa(array $d, array $p): string {
    $v = $d['wariant'] ?? 'tekst';
    $btn = '';
    foreach ($d['przyciski'] ?? [] as $i => [$t, $h]) { $btn .= '<a class="' . ($i ? 'lk' : 'b') . '" href="' . $h . '">' . e($t) . ($i ? ' ' . ikona('arrow-right') : '') . '</a>'; }
    $bok = '';
    if ($v === 'foto' || $v === 'ekran') $bok = '<figure class="pg-f pg-f--' . $v . '">' . pic($d['foto'], $d['alt'], '(max-width: 960px) 100vw, 45vw', '', true) . '</figure>';
    if ($v === 'boks') { foreach ($d['fakty'] as [$ik, $t, $o]) $bok .= '<li><span class="kolo">' . ikona($ik) . '</span><div><b>' . e($t) . '</b><span>' . e($o) . '</span></div></li>'; $bok = '<ul class="pg-fk">' . $bok . '</ul>'; }
    return '<section class="pg pg--' . $v . '" aria-labelledby="pg-h"><div class="wew pg-g"><div>' . crumbs($p['breadcrumb']) . '<h1 id="pg-h">' . e($d['h1']) . '</h1><p class="lead">' . e($d['lead']) . '</p>' . ($btn ? '<p class="pg-a">' . $btn . '</p>' : '') . '</div>' . $bok . '</div></section>';
}
