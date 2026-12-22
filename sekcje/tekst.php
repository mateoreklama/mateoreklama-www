<?php
// Sekcja tekstowa (proza): nagłówek H2 (lub H1 na stronie prawnej) i akapity; opcjonalnie przyciski.
// Dane: ton, h1? | h2?, akapity[] | bloki[[h2, akapit]], akcje?, okruszki?(bool)
function s_tekst(array $d, array $p): string {
    $o = '<section class="tx sekcja ' . e($d['ton'] ?? 'ton-jasny') . '"><div class="container"><div class="prose">';
    if (!empty($d['okruszki'])) { $o .= crumbs($p['breadcrumb']); }
    if (!empty($d['h1'])) { $o .= '<h1 class="tx__h1">' . e($p['h1']) . '</h1>'; }
    if (!empty($d['h2'])) { $o .= '<h2 class="tx__h2">' . hn($d['h2']) . '</h2>'; }
    foreach ($d['akapity'] ?? [] as $a) { $o .= '<p>' . $a . '</p>'; }
    foreach ($d['bloki'] ?? [] as [$hh, $a]) { $o .= '<h2>' . e($hh) . '</h2><p>' . $a . '</p>'; }
    if (!empty($d['akcje'])) { $o .= akcje($d['akcje']); }
    return $o . '</div></div></section>';
}
