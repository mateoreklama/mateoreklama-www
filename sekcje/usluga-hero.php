<?php
// Nagłówek podstrony usługi: okruszki, H1 w skali plakatu, lead, przyciski; po prawej wysokie zdjęcie w kształcie próbki z kolorowym znacznikiem.
// Dane: ton, foto, alt, akcje[[tekst, href]]   (h1/lead/breadcrumb ze strony)
function s_usluga_hero(array $d, array $p): string {
    return '<section class="uh ' . e($d['ton'] ?? 'ton-jasny') . '"><div class="container uh__grid"><div class="uh__txt">' . crumbs($p['breadcrumb']) . '<h1>' . e($p['h1']) . '</h1><p class="uh__lead">' . e($p['lead']) . '</p>' . akcje($d['akcje']) . '</div>'
        . '<div class="uh__foto">' . pic($d['foto'], $d['alt'], '(min-width: 900px) 560px, 100vw', '', true) . '</div></div></section>';
}
