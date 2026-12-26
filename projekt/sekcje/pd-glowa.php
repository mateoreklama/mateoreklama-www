<?php
// Nagłówek podstrony. Warianty: tekst (domyślny), foto (kaseton ze zdjęciem), ekran (zrzut strony w ramce), boks (panel z faktami).
function s_pd_glowa(array $d, array $p): string {
    $v = $d['wariant'] ?? 'tekst';
    $btn = '';
    foreach ($d['przyciski'] ?? [] as $i => [$t, $h]) { $btn .= '<a class="' . ($i ? 'lk' : 'b') . '" href="' . $h . '">' . e($t) . ($i ? ' ' . ikona('arrow-right') : '') . '</a>'; }
    $bok = '';
    if ($v === 'foto' || $v === 'ekran') $bok = '<figure class="pg-f pg-f--' . $v . '">' . pic($d['foto'], $d['alt'], '(max-width: 960px) 100vw, 45vw', '', true) . '</figure>';
    if ($v === 'boks') { foreach ($d['fakty'] as [$ik, $t, $o]) $bok .= '<li><span class="kolo">' . ikona($ik) . '</span><div><b>' . e($t) . '</b><span>' . e($o) . '</span></div></li>'; $bok = '<ul class="pg-fk">' . $bok . '</ul>'; }
    if ($v === 'szyldy') { foreach ($d['szyldy'] as [$t, $h]) $bok .= '<li><a href="' . $h . '">' . e($t) . '</a></li>'; $bok = '<ul class="pg-sz">' . $bok . '</ul>'; }
    if ($v === 'metka') $bok = '<p class="pg-mt"><span><small>już od</small><b>' . nowrap($d['cena']) . '</b><small>' . e($d['pod']) . '</small></span></p>';
    if ($v === 'tablica') { foreach ($d['pozycje'] as [$n, $c]) $bok .= '<li><span>' . e($n) . '</span><small>' . nowrap($c) . '</small><i aria-hidden="true"></i></li>'; $bok = '<ul class="pg-tb">' . $bok . '</ul>'; }
    if ($v === 'kasetony') { foreach ($d['zdjecia'] as [$foto, $alt]) $bok .= pic($foto, $alt, '(max-width: 960px) 100vw, 40vw', '', true); $bok = '<figure class="pg-ks">' . $bok . '</figure>'; }
    if ($v === 'lampy') { foreach ($d['kroki'] as $t) $bok .= '<li><i aria-hidden="true"></i>' . e($t) . '</li>'; $bok = '<ol class="pg-lm">' . $bok . '</ol>'; }
    $skr = '';
    if (!empty($d['skroty'])) { foreach ($d['skroty'] as [$t, $h]) $skr .= '<li><a href="' . $h . '">' . e($t) . '</a></li>'; $skr = '<nav class="uj jasna" aria-label="Na tej stronie"><ul>' . $skr . '</ul></nav>'; }
    return '<section class="pg pg--' . $v . '" aria-labelledby="pg-h"><div class="wew pg-g"><div>' . crumbs($p['breadcrumb']) . '<h1 id="pg-h">' . e($d['h1']) . '</h1><p class="lead">' . e($d['lead']) . '</p>' . ($btn ? '<p class="pg-a">' . $btn . '</p>' : '') . '</div>' . $bok . '</div></section>' . $skr;
}
